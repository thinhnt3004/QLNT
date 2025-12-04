from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.db.session import get_db
from app.models.khach_thue import KhachThue
from app.schemas.khach_schema import KhachResponse

router = APIRouter()

@router.get("/", response_model=List[KhachResponse])
def get_danh_sach_khach(db: Session = Depends(get_db)):
    # Lấy danh sách, người mới nhất lên đầu
    users = db.query(KhachThue).order_by(KhachThue.MaKhach.desc()).all()
    return users