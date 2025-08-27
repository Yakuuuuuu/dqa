from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Any
import numpy as np

from app.core.database import get_db
from app import models, schemas
from app.services.auth import get_current_user
from app.utils.files import load_dataframe
from app.services.analysis import clean_dataframe, compute_summary, compute_correlation, compute_groupby

router = APIRouter()


def _get_owned_dataset(db: Session, user_id: int, dataset_id: int) -> models.Dataset:
    dataset = db.query(models.Dataset).filter(models.Dataset.id == dataset_id, models.Dataset.owner_id == user_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset

@router.post("/summary")
def summary(req: schemas.AnalysisRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)) -> Any:
    dataset = _get_owned_dataset(db, current_user.id, req.dataset_id)
    df = load_dataframe(dataset.storage_path, dataset.file_type)
    cleaned = clean_dataframe(df, **(req.cleaning.model_dump() if req.cleaning else {}))
    return compute_summary(cleaned)

@router.post("/correlation")
def correlation(req: schemas.CorrelationRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)) -> Any:
    dataset = _get_owned_dataset(db, current_user.id, req.dataset_id)
    df = load_dataframe(dataset.storage_path, dataset.file_type)
    return compute_correlation(df, req.columns)

@router.post("/groupby")
def groupby(req: schemas.GroupByRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)) -> Any:
    dataset = _get_owned_dataset(db, current_user.id, req.dataset_id)
    df = load_dataframe(dataset.storage_path, dataset.file_type)
    return compute_groupby(df, req.by, req.agg)

@router.post("/visualize")
def visualize(req: schemas.VisualizationRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)) -> Any:
    dataset = _get_owned_dataset(db, current_user.id, req.dataset_id)
    df = load_dataframe(dataset.storage_path, dataset.file_type)
    chart_type = req.chart_type
    if chart_type in {"line", "bar", "scatter"}:
        data = df[[req.x, req.y]].dropna().to_dict(orient="records")
    elif chart_type == "pie":
        counts = df[req.x].value_counts().reset_index().rename(columns={"index": req.x, req.x: "value"})
        data = counts.to_dict(orient="records")
    elif chart_type == "histogram":
        hist, edges = np.histogram(df[req.x].dropna(), bins=req.bins or 10)
        data = [{"bin": float(edges[i]), "count": int(hist[i])} for i in range(len(hist))]
    else:
        raise HTTPException(status_code=400, detail="Unsupported chart type")
    return {"data": data}