from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload 
from app.db.session import get_db
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc
from app.models.hop_dong import HopDong # Cần import này
from app.models.phong import Phong # Cần import này

router = APIRouter()

@router.get("/history")
def get_utility_history(db: Session = Depends(get_db)):
    """
    API lấy toàn bộ lịch sử ghi chỉ số, join với Phòng và Hợp đồng.
    """
    ds_chi_so = db.query(ChiSoDienNuoc).options(
        # Tải thông tin Hợp đồng, và từ đó tải Phòng
        joinedload(ChiSoDienNuoc.hop_dong).joinedload(HopDong.phong)
    ).all()
    return ds_chi_so