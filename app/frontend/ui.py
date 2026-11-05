"""Қазақша интерфейс. Барлық дерек FastAPI арқылы оқылады және сақталады."""
from decimal import Decimal, InvalidOperation
from collections import Counter
from pathlib import Path
import streamlit as st
from app.frontend.api import APIError, api_request
from app.frontend.export import export_csv
from app.frontend.style import apply_style, render_hero, render_brand

ROOT = Path(__file__).resolve().parents[2]
TYPES = ["Тест", "Емтихан", "Зертханалық жұмыс", "Практикалық тапсырма"]
PAGES = ["Бағалау құралдары", "Құрал қосу", "Құралды өзгерту", "Құралды жою", "Жоба туралы"]
st.set_page_config(page_title="Кафедра қоры", page_icon="📚", layout="wide")
apply_style()

def reset_filters():
    for key, value in {"search": "", "discipline": 0, "author": 0, "kind": "Барлық түр", "min": None, "max": None}.items():
        st.session_state["filter_" + key] = value

def call(method, path, **kwargs):
    try:
        return api_request(method, path, **kwargs)
    except APIError as error:
        st.error(str(error))
        return None

def normalize_criteria(rows):
    result = []
    for row in rows:
        description = str(row.get("Критерий") or "").strip()
        value = row.get("Балл")
        if not description and value is None:
            continue
        try:
            score = Decimal(str(value))
        except (InvalidOperation, ValueError):
            raise ValueError("Әр критерийге дұрыс балл енгізіңіз") from None
        if not description or not score.is_finite() or not (0 < score <= Decimal("9999.99")):
            raise ValueError("Критерий сипаттамасын және нөлден үлкен баллын енгізіңіз")
        result.append({"description": description, "max_score": str(score)})
    if not result:
        raise ValueError("Кемінде бір бағалау критерийі қажет")
    if len({r["description"] for r in result}) != len(result):
        raise ValueError("Критерий сипаттамалары қайталанбауы тиіс")
    return result

def detail(tool):
    a, b, c = st.columns(3)
    a.write(f"**Пән:** {discipline_labels.get(tool['discipline_id'], 'Белгісіз пән')}")
    b.write(f"**Автор:** {teacher_labels.get(tool['author_id'], 'Белгісіз автор')}")
    c.write(f"**Жалпы балл:** {tool['total_score']}")
    st.write(tool["content"])
    st.dataframe([{"Критерий": r["description"], "Максималды балл": float(r["max_score"])} for r in tool["criteria"]],
                 hide_index=True, width="stretch")

with st.sidebar:
    render_brand()
st.sidebar.caption("Материалдарыңызға жылдам қолжетімділік")
if "open_created_tool" in st.session_state:
    st.session_state["page"] = PAGES[0]
    st.session_state["selected_tool"] = st.session_state.pop("open_created_tool")
    reset_filters()
page = st.sidebar.radio("Бөлім", PAGES, key="page")
st.sidebar.divider()
if st.sidebar.button("Деректерді жаңарту", width="stretch"):
    st.rerun()
st.sidebar.divider()
st.sidebar.caption("Какеше Акерке · ИС-24А")
st.sidebar.caption("Оқу жобасы · 2026")
render_hero("Бағалау құралдары қоры" if page == PAGES[0] else page)
if "notice" in st.session_state:
    st.success(st.session_state.pop("notice"))
try:
    references = api_request("GET", "/reference-data")
    all_tools = api_request("GET", "/assessment-tools")
except APIError as error:
    st.error(str(error))
    st.info("Алдымен жоба папкасындағы бөлек терминалда серверді іске қосыңыз, содан кейін «Деректерді жаңарту» басыңыз.")
    st.code(r".\venv\Scripts\python.exe -m uvicorn app.main:app --port 8001", language="powershell")
    st.stop()
discipline_labels = {r["id"]: r["label"] for r in references["disciplines"]}
teacher_labels = {r["id"]: r["label"] for r in references["teachers"]}
tool_labels = {t["id"]: f"№{t['id']} · {t['title']}" for t in all_tools}
st.sidebar.success("Сервермен байланыс бар")
m1, m2, m3 = st.columns(3)
with m1.container(key="stat_tools"):
    st.metric("Бағалау құралдары", len(all_tools), border=True)
with m2.container(key="stat_subjects"):
    st.metric("Оқу пәндері", len(discipline_labels), border=True)
with m3.container(key="stat_criteria"):
    st.metric("Бағалау критерийлері", sum(len(t["criteria"]) for t in all_tools), border=True)

if page == "Бағалау құралдары":
    st.subheader("Құралдар қоры")
    st.caption("Қажетті материалды табыңыз, толық мазмұнын қараңыз немесе нәтижені файлға жүктеңіз.")
    with st.container(key="filter_panel"):
        a, b, c = st.columns([2, 1, 1])
        search = a.text_input("Атауы бойынша іздеу", placeholder="Мысалы, SQL", key="filter_search", live=True)
        discipline = b.selectbox("Пән", [0] + list(discipline_labels), format_func=lambda k: discipline_labels.get(k, "Барлық пән"), key="filter_discipline")
        author = c.selectbox("Автор", [0] + list(teacher_labels), format_func=lambda k: teacher_labels.get(k, "Барлық автор"), key="filter_author")
        a, b, c = st.columns(3)
        kind = a.selectbox("Құрал түрі", ["Барлық түр"] + TYPES, key="filter_kind")
        minimum = b.number_input("Ең төменгі жалпы балл", min_value=0.0, value=None, key="filter_min")
        maximum = c.number_input("Ең жоғарғы жалпы балл", min_value=0.0, value=None, key="filter_max")
        st.button("Сүзгілерді тазарту", on_click=reset_filters)
    if minimum is not None and maximum is not None and minimum > maximum:
        st.error("Ең төменгі балл жоғарғы баллдан үлкен болмауы тиіс")
        st.stop()
    values = {"search": search.strip(), "discipline_id": discipline, "author_id": author,
              "tool_type": None if kind == "Барлық түр" else kind, "min_score": minimum, "max_score": maximum}
    params = {k: v for k, v in values.items() if v is not None and v != "" and not (k.endswith("_id") and v == 0)}
    tools = call("GET", "/assessment-tools", params=params) if params else all_tools
    if tools is not None:
        st.caption(f"Табылды: {len(tools)} құрал")
        if not tools:
            st.info("Бұл шарттарға сәйкес құрал табылмады. Сүзгілерді өзгертіп көріңіз.")
        else:
            st.download_button(
                "CSV файлын жүктеу", data=export_csv(tools, discipline_labels, teacher_labels),
                file_name="bagalau_quraldary.csv", mime="text/csv",
                help="Ағымдағы сүзгіге сәйкес құралдарды Excel үшін жүктеу.",
            )
            st.dataframe([{"№": t["id"], "Атауы": t["title"], "Түрі": t["tool_type"],
                           "Пән": discipline_labels.get(t["discipline_id"], ""), "Автор": teacher_labels.get(t["author_id"], ""),
                           "Жалпы балл": float(t["total_score"])} for t in tools], hide_index=True, width="stretch",
                         column_config={"№": st.column_config.NumberColumn(width="small"),
                                        "Атауы": st.column_config.TextColumn(width="large"),
                                        "Жалпы балл": st.column_config.NumberColumn(format="%.2f")})
            tool_ids = [t["id"] for t in tools]
            if st.session_state.get("selected_tool") not in tool_ids:
                st.session_state["selected_tool"] = tool_ids[0]
            chosen = st.selectbox("Толық көру үшін құралды таңдаңыз", tool_ids, format_func=tool_labels.get, key="selected_tool")
            current = next(t for t in tools if t["id"] == chosen)
            with st.expander(current["title"], expanded=True):
                detail(current)

    with st.expander("📊 Қор статистикасы"):
        st.caption("Статистика бүкіл қор бойынша есептеледі; төмендегі іздеу сүзгілеріне тәуелді емес.")
        if all_tools:
            by_subject = Counter(t["discipline_id"] for t in all_tools)
            by_type = Counter(t["tool_type"] for t in all_tools)
            left, right = st.columns(2)
            with left:
                st.markdown("**Пәндер бойынша материалдар**")
                st.bar_chart({"Пән": [discipline_labels.get(key, "Белгісіз пән") for key in by_subject],
                              "Құрал саны": list(by_subject.values())},
                             x="Пән", y="Құрал саны", horizontal=True, color="#2855E8", height=240)
            with right:
                st.markdown("**Бағалау құралдарының түрлері**")
                st.bar_chart({"Түрі": list(by_type), "Құрал саны": list(by_type.values())},
                             x="Түрі", y="Құрал саны", horizontal=True, color="#687C9B", height=240)
        else:
            st.info("Алғашқы материал қосылғанда статистика пайда болады.")

elif page in ("Құрал қосу", "Құралды өзгерту"):
    editing = page == "Құралды өзгерту"
    st.subheader(page)
    st.caption("Материалдың мәліметтері мен бағалау талаптарын толтырыңыз. Жалпы балл критерийлерден автоматты есептеледі.")
    if not discipline_labels or not teacher_labels:
        st.info("Алдымен бастапқы пәндер мен оқытушыларды seed.py арқылы енгізіңіз.")
        st.stop()
    current = None
    if editing:
        if not all_tools:
            st.info("Өзгертетін құрал жоқ. «Құрал қосу» бөлімінен жаңасын жасаңыз.")
            st.stop()
        chosen = st.selectbox("Өзгертетін құрал", list(tool_labels), format_func=tool_labels.get)
        current = call("GET", f"/assessment-tools/{chosen}")
        if current is None:
            st.stop()
    form_key = f"edit_{current['id']}" if editing else f"create_{st.session_state.get('create_generation', 0)}"
    initial = current or {"title": "", "content": "", "tool_type": TYPES[0], "discipline_id": next(iter(discipline_labels)), "author_id": next(iter(teacher_labels))}
    criteria = ([{"Критерий": c["description"], "Балл": float(c["max_score"])} for c in current["criteria"]]
                if editing else [{"Критерий": "Дұрыс орындалуы", "Балл": 20.0}, {"Критерий": "Шешімді түсіндіру", "Балл": 10.0}])
    with st.form(form_key):
        title = st.text_input("Құрал атауы", value=initial["title"], max_chars=200)
        a, b, c = st.columns(3)
        discipline = a.selectbox("Пән", list(discipline_labels), index=list(discipline_labels).index(initial["discipline_id"]), format_func=discipline_labels.get)
        author = b.selectbox("Автор", list(teacher_labels), index=list(teacher_labels).index(initial["author_id"]), format_func=teacher_labels.get)
        kind = c.selectbox("Құрал түрі", TYPES, index=TYPES.index(initial["tool_type"]))
        content = st.text_area("Тапсырманың мазмұны", value=initial["content"], height=140, max_chars=20000)
        st.markdown("**Бағалау критерийлері**")
        st.caption("Әр критерийге сипаттама мен нөлден үлкен балл енгізіңіз. Төменгі жол арқылы жаңа критерий қосуға болады.")
        rows = st.data_editor(criteria, num_rows="dynamic", hide_index=True, width="stretch", key=form_key + "_criteria",
                              column_config={"Критерий": st.column_config.TextColumn("Бағалау критерийі", required=True),
                                             "Балл": st.column_config.NumberColumn("Максималды балл", min_value=0.01, max_value=9999.99, step=0.5, format="%.2f", required=True)})
        submitted = st.form_submit_button("Өзгерістерді сақтау" if editing else "Құралды қосу", type="primary")
    if submitted:
        try:
            if not title.strip() or not content.strip():
                raise ValueError("Құрал атауы мен тапсырманың мазмұнын толтырыңыз")
            normalized = normalize_criteria(rows)
            payload = {"title": title.strip(), "discipline_id": discipline, "author_id": author, "tool_type": kind, "content": content.strip()}
            if editing:
                payload = {k: v for k, v in payload.items() if v != current[k]}
                if normalized != normalize_criteria(criteria):
                    payload["criteria"] = normalized
                if not payload:
                    st.info("Өзгертілген мән жоқ.")
                else:
                    saved = api_request("PATCH", f"/assessment-tools/{current['id']}", data=payload)
                    st.session_state["notice"] = f"№{saved['id']} құралдың өзгерістері сақталды."
                    st.rerun()
            else:
                payload["criteria"] = normalized
                saved = api_request("POST", "/assessment-tools", data=payload)
                st.session_state["notice"] = f"№{saved['id']} бағалау құралы қосылды."
                st.session_state["create_generation"] = st.session_state.get("create_generation", 0) + 1
                st.session_state["open_created_tool"] = saved["id"]
                st.rerun()
        except (ValueError, APIError) as error:
            st.error(str(error))

elif page == "Құралды жою":
    st.subheader("Бағалау құралын жою")
    if not all_tools:
        st.info("Жоятын құрал жоқ.")
        st.stop()
    chosen = st.selectbox("Жоятын құрал", list(tool_labels), format_func=tool_labels.get)
    current = next(t for t in all_tools if t["id"] == chosen)
    st.markdown(f"**Таңдалған құрал: {current['title']}**")
    detail(current)
    st.warning("Бұл құрал және оған тиесілі барлық бағалау критерийлері базадан жойылады.")
    confirmed = st.checkbox("Осы құралды және оның критерийлерін жоюды растаймын", key=f"confirm_delete_{chosen}")
    if st.button("Құралды жою", type="primary", disabled=not confirmed):
        try:
            api_request("DELETE", f"/assessment-tools/{chosen}")
            st.session_state["notice"] = f"№{chosen} бағалау құралы жойылды."
            st.rerun()
        except APIError as error:
            st.error(str(error))
else:
    st.subheader("Жоба туралы")
    st.caption("Жобаның мақсаты, жұмыс тәртібі және құрылымы")
    overview, guide, architecture, author = st.tabs(["Жоба мақсаты", "Қолдану нұсқаулығы", "Жүйе құрылымы", "Автор"])
    with overview:
        with st.container(border=True):
            st.subheader("Бағалау материалдарына ортақ кеңістік")
            st.write("Жүйе кафедра оқытушыларының тесттерін, емтихан сұрақтарын, практикалық және зертханалық тапсырмаларын бір қорда жинақтайды. Әр материал пәнге және авторға байланыстырылып, нақты бағалау критерийлерімен толықтырылады.")
            st.write("Мақсаты — материалды іздеуге кететін уақытты қысқартып, бағалау талаптарын түсінікті әрі бірізді сақтау.")
        left, right = st.columns(2)
        with left.container(border=True):
            st.markdown("### 📚 Бірізді қор")
            st.write("Пән, автор және құрал түрі бойынша реттелген материалдар. Мазмұн мен критерийлерді бір жерден қарау.")
        with right.container(border=True):
            st.markdown("### 🎯 Айқын бағалау")
            st.write("Әр критерийдің максималды балы белгіленеді. Құралдың жалпы балы критерийлер қосындысынан есептеледі.")
        with st.container(border=True):
            st.markdown("**Негізгі мүмкіндіктер**")
            st.write("Іздеу және сүзгілеу · Материал қосу · Ішінара өзгерту · Растау арқылы жою · CSV экспорты")
            st.caption("Бұл — оқу жобасы. Жүйеде пайдаланушы аккаунттары мен қолжетімділік рөлдері әзірге іске асырылмаған.")
    with guide:
        for title, description in [
            ("01 · Материалды табу", "«Бағалау құралдары» бөлімінде атауды енгізіңіз. Пән, автор, түр және жалпы балл шектері арқылы нәтижені нақтылаңыз."),
            ("02 · Толық мәліметті қарау", "Кестенің астындағы тізімнен құралды таңдаңыз: оның мазмұны, авторы және бағалау критерийлері ашылады."),
            ("03 · Жаңа құрал қосу", "«Құрал қосу» бөлімінде атау, пән, автор, түр және мазмұнды толтырыңыз. Кемінде бір критерий мен нөлден үлкен балл енгізіп, «Құралды қосу» басыңыз."),
            ("04 · Өзгерту немесе жою", "Тиісті бөлімнен құралды таңдаңыз. Өзгерістерді сақтаңыз немесе жоюды растау белгісін қойып, жою батырмасын басыңыз."),
            ("05 · Нәтижені жүктеу", "Қор бетіндегі «CSV файлын жүктеу» батырмасы ағымдағы сүзгі нәтижесін сақтайды. Файлды Excel-де ашуға болады."),
        ]:
            with st.container(border=True):
                st.markdown(f"**{title}**")
                st.write(description)
    with architecture:
        st.markdown("### Деректер қалай сақталады?")
        st.write("Streamlit формасы → HTTP сұранысы → FastAPI → SQLModel сессиясы → SQLite базасы")
        st.write("Интерфейс мәліметтерді серверден сұрайды. Сервер енгізілген мәндерді тексеріп, дұрыс деректерді базаға сақтайды және нәтижені интерфейске қайтарады.")
        st.markdown("**Технологиялар:** Python · Streamlit · Requests · FastAPI · SQLModel · SQLite · Docker Compose · pytest")
        st.markdown("**Алты кесте:** кафедра, оқытушы, пән, бағалау құралы, критерий және оқытушы–пән байланысы.")
        st.caption("Бір кафедрада бірнеше оқытушы мен пән бар. Бір құралда бірнеше критерий болады. Оқытушылар мен пәндер арасында көпке-көп байланыс орнатылған.")
        with st.expander("ER-диаграмма", expanded=True):
            st.image(str(ROOT / "docs/er_diagram_lab2.png"), caption="Алғашқы және сыртқы кілттер, кестелер арасындағы байланыстар")
        with st.expander("Кластар диаграммасы"):
            st.image(str(ROOT / "docs/class_diagram.png"))
        with st.expander("Тізбектік диаграмма"):
            st.image(str(ROOT / "docs/sequence_diagram.png"))
        st.info("Docker нұсқасында интерфейс пен сервер бөлек контейнерлерде жұмыс істейді. База volume ішінде сақталып, контейнерлерді қайта іске қосқанда жоғалмайды.")
    with author:
        with st.container(border=True):
            st.subheader("Какеше Акерке")
            st.write("**Тобы:** ИС-24А")
            st.write("**Пәні:** Ақпараттық жүйелердің қолданбалы бағдарламалық қамтылымы")
            st.write("**Жыл:** 2026")
            st.write("Жоба жеті зертханалық жұмыстың нәтижесін біріктіреді: деректерді жобалау, ORM, REST API, CRUD, интерфейс, контейнерлеу және автоматтандырылған тестілеу.")
            st.link_button("GitHub-та жобаны қарау ↗", "https://github.com/kakeseakerke02-oss/applied-is-project-2026-department")
        st.caption("ИИ көмекшілері жоба құрылымын дайындау, кодты талдау және тест сценарийлерін құрастыру кезінде қолданылды.")
