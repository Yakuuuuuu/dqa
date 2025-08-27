from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import auth, users, datasets, analysis, reports
from app.core.database import Base, engine

app = FastAPI(title="Smart Data Analyst Dashboard API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def on_startup():
    Base.metadata.create_all(bind=engine)

@app.get("/health")
async def health():
    return {"status": "ok"}

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(datasets.router, prefix="/datasets", tags=["datasets"])
app.include_router(analysis.router, prefix="/analysis", tags=["analysis"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])