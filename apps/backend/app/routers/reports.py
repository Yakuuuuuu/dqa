from io import BytesIO
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from app.core.database import get_db
from app import models, schemas
from app.services.auth import get_current_user
from app.utils.files import load_dataframe
from app.services.analysis import clean_dataframe, compute_summary

router = APIRouter()


def _get_owned_dataset(db: Session, user_id: int, dataset_id: int) -> models.Dataset:
    dataset = db.query(models.Dataset).filter(models.Dataset.id == dataset_id, models.Dataset.owner_id == user_id).first()
    if not dataset:
        raise HTTPException(status_code=404, detail="Dataset not found")
    return dataset

@router.post("/pdf")
def generate_pdf(req: schemas.ReportRequest, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    dataset = _get_owned_dataset(db, current_user.id, req.dataset_id)
    df = load_dataframe(dataset.storage_path, dataset.file_type)
    cleaned = df
    if req.include_summary:
        cleaned = clean_dataframe(df)
        summary = compute_summary(cleaned)
    else:
        summary = {"numeric": {}, "categorical": {}}

    buffer = BytesIO()
    p = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    p.setFont("Helvetica-Bold", 16)
    p.drawString(40, y, req.title or "Analysis Report")
    y -= 30

    p.setFont("Helvetica", 12)
    p.drawString(40, y, f"Dataset: {dataset.name} ({dataset.original_filename})")
    y -= 20
    p.drawString(40, y, f"Rows: {dataset.num_rows}  Columns: {dataset.num_columns}")
    y -= 30

    if req.include_summary and summary.get("numeric"):
        p.setFont("Helvetica-Bold", 14)
        p.drawString(40, y, "Numeric Summary (mean, std, min, 50%, max)")
        y -= 20
        p.setFont("Helvetica", 10)
        for col, stats in summary["numeric"].items():
            line = f"{col}: mean={stats['mean']:.3f}, std={stats['std']:.3f}, min={stats['min']:.3f}, med={stats['50%']:.3f}, max={stats['max']:.3f}"
            if y < 60:
                p.showPage()
                y = height - 50
            p.drawString(40, y, line)
            y -= 14

    p.showPage()
    p.save()
    buffer.seek(0)
    filename = f"report_{dataset.id}.pdf"
    return StreamingResponse(buffer, media_type="application/pdf", headers={"Content-Disposition": f"attachment; filename={filename}"})