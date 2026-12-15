# FastAPI WebSocket Real-Time Guruh Chat Platformasi — To‘liyev Bunyod Bekbergan o‘g‘li

> **Al-Xorazmiy Vorislari • 10-sinf (1004-guruh) Choraklik Loyiha**

- **Muallif (O'quvchi):** To‘liyev Bunyod Bekbergan o‘g‘li
- **Yo'nalish:** Advanced Python Back-end va Prompt Engineering (`axvhub.uz/10-sinf-python`)
- **Mavzu:** II-bob · FastAPI — Real-time ilova (WebSocket)
- **Loyiha turi:** `DYNAMIC`

## Loyiha tavsifi
FastAPI WebSocket xonalari (rooms), jonli foydalanuvchilar soni, xabarlar tarixi va zamonaviy HTML/JS chat interfeysi + Docker.

## Fayllar tuzilmasi
- `.env.example`
- `.gitignore`
- `Dockerfile`
- `app/__init__.py`
- `app/config.py`
- `app/main.py`
- `docker-compose.yml`
- `requirements.txt`
- `tests/test_app.py`

## Ishga tushirish (Lokal)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Docker orqali ishga tushirish
```bash
docker compose up --build
```
