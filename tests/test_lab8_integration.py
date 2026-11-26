"""ЛР №8: API, сессия және SQLite базасы бірге тексерілетін сценарийлер."""

import importlib

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from app.database.db import get_session, make_engine
from app.database.models import AssessmentTool, Criterion
from seed import seed


@pytest.fixture
def integrated_client(tmp_path, monkeypatch):
    """Негізгі базаға тимейтін толық FastAPI + SQLModel + SQLite тізбегі."""
    main = importlib.import_module("app.main")
    engine = make_engine(tmp_path / "integration.db", echo=False)
    seed(engine)

    def override_session():
        with Session(engine) as session:
            yield session

    monkeypatch.setattr(main, "init_db", lambda: None)
    original = main.app.dependency_overrides.copy()
    main.app.dependency_overrides[get_session] = override_session
    try:
        with TestClient(main.app) as client:
            yield client, engine
    finally:
        main.app.dependency_overrides.clear()
        main.app.dependency_overrides.update(original)
        engine.dispose()


def valid_tool(title="Интеграциялық сценарий"):
    return {
        "discipline_id": 1,
        "author_id": 1,
        "title": title,
        "tool_type": "Тест",
        "content": "REST API мен база арасындағы толық сценарий.",
        "criteria": [
            {"description": "Дұрыс жауап", "max_score": "20.00"},
            {"description": "Түсіндіру", "max_score": "10.00"},
        ],
    }


def test_create_filter_update_and_delete_flow(integrated_client):
    client, engine = integrated_client
    created = client.post("/assessment-tools", json=valid_tool())
    assert created.status_code == 201
    tool_id = created.json()["id"]
    assert created.json()["total_score"] == "30.00"

    found = client.get("/assessment-tools", params={"search": "интеграциялық", "min_score": 30})
    assert found.status_code == 200
    assert [item["id"] for item in found.json()] == [tool_id]

    changed = client.patch(f"/assessment-tools/{tool_id}", json={"title": "Жаңартылған интеграция"})
    assert changed.status_code == 200
    assert changed.json()["content"] == valid_tool()["content"]

    assert client.delete(f"/assessment-tools/{tool_id}").status_code == 204
    with Session(engine) as session:
        assert session.get(AssessmentTool, tool_id) is None
        assert session.exec(select(Criterion).where(Criterion.assessment_tool_id == tool_id)).all() == []


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        (b"{", 422),
        (b'{"title": "x"}', 422),
        ('{"discipline_id": 1, "author_id": 1, "title": "x", "tool_type": "Тест", "content": "x", "criteria": []}'.encode("utf-8"), 422),
    ],
)
def test_invalid_json_or_incomplete_payload_changes_nothing(integrated_client, raw, expected):
    client, engine = integrated_client
    before = client.get("/assessment-tools").json()
    response = client.post("/assessment-tools", content=raw, headers={"Content-Type": "application/json"})
    assert response.status_code == expected
    assert client.get("/assessment-tools").json() == before
    with Session(engine) as session:
        assert len(session.exec(select(AssessmentTool)).all()) == 5


def test_error_responses_do_not_expose_database_details(integrated_client):
    client, _ = integrated_client
    response = client.post("/assessment-tools", json={**valid_tool(), "author_id": 99999})
    assert response.status_code == 404
    body = response.text.casefold()
    assert "sqlite" not in body
    assert "traceback" not in body
    assert "database" not in body
