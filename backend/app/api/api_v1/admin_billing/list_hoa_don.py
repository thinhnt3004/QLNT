# File: backend/app/api/api_v1/admin_billing/list_hoa_don.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload 
from app.db.session import get_db
from app.models.hoa_don import HoaDon 
# --- BỔ SUNG DÒNG NÀY ĐỂ FIX LỖI ---
from app.models.hop_dong import HopDong 
# ------------------------------------

router = APIRouter()

@router.get("/list-invoices")
def get_danh_sach_hoa_don(db: Session = Depends(get_db)):
    """
    Lấy danh sách tất cả các hóa đơn đã được lập (HoaDon).
    """
    ds_hoa_don = db.query(HoaDon).options(
        # Bây giờ HopDong đã được định nghĩa và code sẽ chạy
        joinedload(HoaDon.hop_dong).joinedload(HopDong.phong), 
        joinedload(HoaDon.hop_dong).joinedload(HopDong.khach_thue)
    ).all()
    return ds_hoa_don