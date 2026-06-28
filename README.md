# Layero Fullstack Demo — Vite + FastAPI

Демо «fullstack split» для [Layero](https://layero.ru): статический Vite-SPA +
бэкенд на FastAPI. Фронтенд раздаётся как статика из Object Storage, запросы
`/api/*` на том же хосте edge маршрутизирует в контейнер с FastAPI — без CORS и
без зашитого в сборку URL бэкенда.

Живой деплой: https://valya-fullstack-demo.layero.ru

## Структура

```
backend/      FastAPI-приложение (все роуты под /api)
  main.py
  requirements.txt
frontend/     Vite SPA (статика → S3/CDN)
  index.html
  src/main.js
  package.json
layero.json   Конфиг Layero: где фронт, где бэк, какой api_prefix
```

`layero.json`:

```json
{
  "frontend": { "root": "frontend", "output": "dist" },
  "backend":  { "root": "backend",  "runtime": "python_web" },
  "api_prefix": "/api"
}
```

## Как это работает

- `frontend/` собирается через `vite build` → `dist/` раздаётся как статика.
- `backend/` поднимается как `python_web`-рантайм (uvicorn), все роуты под `/api`.
- Edge на хосте деплоя отдаёт SPA из S3, а `/api/*` (без срезания префикса)
  проксирует в FastAPI-контейнер. Один origin, один хост — same-origin fetch.

## Локальный запуск

Бэкенд:

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Фронтенд:

```bash
cd frontend
npm install
npm run build      # сборка в dist/
# для дев-сервера: npx vite
```

## API

| Метод | Путь              | Ответ                                            |
|-------|-------------------|--------------------------------------------------|
| GET   | `/api/hello`      | `{ "message": "hello from FastAPI", "served_by": "<host>" }` |
| GET   | `/api/health`     | `{ "ok": true, "port": "<PORT>" }`               |
| GET   | `/api/echo/{val}` | `{ "echo": "<val>" }`                             |
