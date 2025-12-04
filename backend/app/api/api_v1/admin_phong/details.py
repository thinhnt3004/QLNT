# File: backend/app/api/api_v1/admin_phong/details.py

import re
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.encoders import jsonable_encoder
from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from app.db.session import get_db
from app.models.phong import Phong
from app.models.hop_dong import HopDong 
from app.models.khach_thue import KhachThue

router = APIRouter()

@router.get("/details/{so_phong}")
def get_room_details(so_phong: str, db: Session = Depends(get_db)):
    """
    Lấy chi tiết phòng và hợp đồng đang hoạt động.
    Xử lý thông minh: Chấp nhận cả 'P.101' lẫn '101'.
    """
    
   
    raw_input = so_phong.strip()
    clean_number = raw_input.upper().replace('P', '').replace('.', '').replace(' ', '')
    
   
    room = db.query(Phong).filter(Phong.SoPhong == raw_input).first()
    
    # Cách B: Nếu không thấy, tìm theo số đã làm sạch (Ví dụ DB lưu '101' nhưng gửi 'P.101')
    if not room:
        room = db.query(Phong).filter(Phong.SoPhong == clean_number).first() 
    if not room:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Không tìm thấy phòng số '{so_phong}' (hoặc '{clean_number}') trong hệ thống."
        )
    active_contract = db.query(HopDong).filter(
        HopDong.MaPhong == room.MaPhong,
       
        HopDong.TrangThai.like("%DANG_HOAT_DONG%") 
    ).options(
        joinedload(HopDong.khach_thue) # Kéo thông tin khách về luôn
    ).first()
    if room.TrangThai == "DANG_O" and not active_contract:
       
        return {
            "room_info": room,
            "active_contract": None,
            "warning": "Phòng đang ở nhưng không tìm thấy Hợp đồng Active!"
        }

    return {
        "room_info": room,
        "active_contract": active_contract
    }

@router.delete("/{ma_phong}")
def delete_room(ma_phong: int, db: Session = Depends(get_db)):
    room = db.query(Phong).get(ma_phong)
    if not room:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Phòng không tồn tại.")
    if room.TrangThai != "TRONG":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, 
                            detail=f"Không thể xóa phòng {room.SoPhong} vì trạng thái là '{room.TrangThai}'. Chỉ xóa được phòng trống.")
    db.delete(room)
    db.commit()
    return {"message": f"Đã xóa thành công phòng {room.SoPhong}."}
