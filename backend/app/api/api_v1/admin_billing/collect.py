from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.hoa_don import HoaDon
from datetime import datetime

router = APIRouter()

@router.put("/collect/{hoa_don_id}")
def collect_payment(hoa_don_id: int, db: Session = Depends(get_db)):
    """
    API để đánh dấu một hóa đơn là đã thanh toán (DA_THANH_TOAN).
    """
    hoa_don = db.query(HoaDon).filter(HoaDon.MaHoaDon == hoa_don_id).first()
    
    if not hoa_don:
        raise HTTPException(status_code=404, detail="Không tìm thấy hóa đơn này.")
        
    if hoa_don.TrangThai == 'DA_THANH_TOAN':
        raise HTTPException(status_code=400, detail="Hóa đơn này đã được thanh toán rồi.")

    hoa_don.TrangThai = 'DA_THANH_TOAN'
    hoa_don.NgayThanhToan = datetime.now() 
    
    db.commit()
    return {"message": f"Hóa đơn #{hoa_don_id} đã được đánh dấu là ĐÃ THANH TOÁN."}