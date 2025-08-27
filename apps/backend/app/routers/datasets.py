import os
from typing import List
from fastapi import APIRouter, Depends, File, UploadFile, Form, HTTPException
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db
from app import models, schemas
from app.services.auth import get_current_user
from app.utils.files import ensure_dir, generate_storage_path, load_dataframe, new_parquet_path

router = APIRouter()

@router.post("/upload", response_model=schemas.DatasetOut)
async def upload_dataset(
    name: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    ensure_dir(settings.data_storage_path)
    temp_path, ext = generate_storage_path(settings.data_storage_path, file.filename)

    with open(temp_path, "wb") as f:
        f.write(await file.read())

    try:
        df = load_dataframe(temp_path, ext)
    except Exception as e:
        os.remove(temp_path)
        raise HTTPException(status_code=400, detail=f"Failed to parse file: {e}")

    # Convert to Parquet for efficient storage
    parquet_path = new_parquet_path(settings.data_storage_path)
    try:
        df.to_parquet(parquet_path, index=False)
    except Exception as e:
        os.remove(temp_path)
        raise HTTPException(status_code=500, detail=f"Failed to store dataset: {e}")
    finally:
        try:
            os.remove(temp_path)
        except Exception:
            pass

    dataset = models.Dataset(
        owner_id=current_user.id,
        name=name,
        original_filename=file.filename,
        storage_path=parquet_path,
        file_type=".parquet",
        num_rows=int(df.shape[0]),
        num_columns=int(df.shape[1]),
        columns=list(df.columns),
    )
    db.add(dataset)
    db.commit()
    db.refresh(dataset)
    return dataset

@router.get("/", response_model=List[schemas.DatasetOut])
def list_datasets(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    datasets = db.query(models.Dataset).filter(models.Dataset.owner_id == current_user.id).order_by(models.Dataset.created_at.desc()).all()
    return datasets

@router.get("/{dataset_id}", response_model=schemas.DatasetOut)
def get_dataset(dataset_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    dataset = db.query(models.Dataset).filter(models.Dataset.id == dataset_id, models.Dataset.owner_id == current_user.id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset