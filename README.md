# Smart Data Analyst Dashboard

A full-stack web application for uploading, cleaning, analyzing, visualizing, and reporting on datasets.

## Stack
- Backend: FastAPI (Python), SQLAlchemy, PostgreSQL, JWT
- Frontend: React (Vite + TypeScript), Tailwind CSS, Recharts
- Data: pandas, numpy, scikit-learn (optional)
- Reporting: reportlab
- Container: Docker, docker-compose

## Quickstart (Docker)
1. Copy env
```bash
cp .env.example .env
```
2. Start services
```bash
docker compose up --build
```
3. Open frontend at http://localhost:5173 and API at http://localhost:8000/docs

## Local Dev (without Docker)
- Backend
```bash
cd apps/backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```
- Frontend
```bash
cd apps/frontend
npm install
npm run dev
```

## Project Structure
```
apps/
  backend/
  frontend/
```

## License
MIT