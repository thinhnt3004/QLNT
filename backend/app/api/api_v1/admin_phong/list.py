from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.phong import Phong
from app.schemas.phong_schema import PhongResponse

router = APIRouter()

@router.get("/", response_model=List[PhongResponse])
def get_danh_sach_phong(db: Session = Depends(get_db)):
    return db.query(Phong).all()
@router.get("/", response_model=List[PhongResponse])
def get_danh_sach_phong(db: Session = Depends(get_db)):
    # Sử dụng joinedload để lấy thông tin LoaiPhong đi kèm
    rooms = db.query(Phong).options(joinedload(Phong.loai_phong)).all()
    return rooms