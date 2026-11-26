# ЛР №8 — орындау нұсқаулығы

## 1. Барлық автоматты және интеграциялық тесттер

```powershell
.\venv\Scripts\python.exe -m pytest -v
```

Күтілетін нәтиже: `passed`. Тесттер негізгі `database.db` файлына жазбайды.

## 2. Қауіпсіздік аудиті

```powershell
.\venv\Scripts\python.exe -m bandit -r app -ll
```

`-ll` орта және жоғары деңгейлі табылған мәселелерді көрсетеді.

## 3. Жүктемелік тест

Алдымен Docker арқылы API қосулы болуы қажет:

```powershell
docker compose up --build
```

Басқа терминалда 5 виртуалды пайдаланушыны 1 минут тексеру:

```powershell
.\venv\Scripts\python.exe -m locust -f locustfile.py --host http://127.0.0.1:8000 --headless -u 5 -r 1 -t 1m --csv=docs/load_5_users
```

20, 50, 100 пайдаланушы сценарийлері үшін тек `-u`, `-r`, `-t` мәндерін өзгертіңіз.
`docs/load_*.csv` файлдары Git-ке қосылмайды: олар өлшенген нақты нәтижелер,
оларды тек өз компьютеріңізде алған соң есепке тіркеу керек.

## 4. CI/CD

`.github/workflows/quality.yml` әр push және pull request кезінде Python 3.12-де
тәуелділіктерді орнатады, pytest-ті және Bandit аудитін іске қосады.
GitHub-та Actions бетінде жасыл белгі шықса, pipeline сәтті өткенін көрсетіңіз.

## Қорғауға арналған нақты нәтижелер

| Бағыт | Дәлел |
|---|---|
| REST API және база | `test_lab8_integration.py` құралды қосу → іздеу → өзгерту → жою тізбегін тексереді |
| Транзакция | Жарамсыз JSON/бос критерийден кейін база өзгермегені тексеріледі |
| Қауіпсіздік | Қате жауапта SQLite, traceback, database жолдары жоқ; Bandit іске қосылады |
| Жүктеме | Locust CSV: request count, failure count, median және p95 уақыт |
| CI/CD | GitHub Actions-тегі Quality checks workflow |
