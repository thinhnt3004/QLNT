from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.loai_phong import LoaiPhong
from app.schemas.loai_phong_schema import LoaiPhongResponse

router = APIRouter()

@router.get("/", response_model=List[LoaiPhongResponse])
def get_loai_phong(db: Session = Depends(get_db)):
    return db.query(LoaiPhong).all()