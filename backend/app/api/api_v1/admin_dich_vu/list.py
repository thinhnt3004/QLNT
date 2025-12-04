from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.dich_vu import DichVu
from app.schemas.dich_vu_schema import DichVuResponse

router = APIRouter()

@router.get("/", response_model=List[DichVuResponse])
def get_danh_sach_dich_vu(db: Session = Depends(get_db)):
    return db.query(DichVu).all()