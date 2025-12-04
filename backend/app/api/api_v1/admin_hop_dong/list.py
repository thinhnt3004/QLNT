from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload
from typing import List
from app.db.session import get_db
from app.models.hop_dong import HopDong
# Bạn có thể tạo schema HopDongResponse nếu muốn chuẩn chỉ, 
# hoặc trả về trực tiếp model (FastAPI sẽ tự convert)

router = APIRouter()

@router.get("/")
def get_contracts(db: Session = Depends(get_db)):
    # Lấy danh sách hợp đồng kèm thông tin Phòng và Khách
    contracts = db.query(HopDong).options(
        joinedload(HopDong.phong),
        joinedload(HopDong.khach_thue)
    ).all()
    return contracts