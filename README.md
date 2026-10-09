# Trading Platform

Multi-agent PAMM trading platform avec frontend Angular 16 et backend Python FastAPI.

## Démarrage local

### Backend

```bash
cd backend
pip install -r requirements.txt
python -m app.db.seed
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm start
```

### Docker Compose

```bash
docker compose up --build
```

## Structure

- `backend/` : API FastAPI, modèles PAMM, DB, endpoints agents
- `frontend/` : application Next.js App Router, page marketplace agents
- `docker-compose.yml` : backend, frontend, Postgres, Redis
