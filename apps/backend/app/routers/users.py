from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app import models, schemas
from app.services.auth import get_current_user, get_password_hash

router = APIRouter()

@router.put("/me", response_model=schemas.UserOut)
def update_me(update: schemas.UserUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    if update.full_name is not None:
        current_user.full_name = update.full_name
    if update.password is not None and update.password.strip():
        current_user.hashed_password = get_password_hash(update.password)
    db.add(current_user)
    db.commit()
    db.refresh(current_user)
    return current_user