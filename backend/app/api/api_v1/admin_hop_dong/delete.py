from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.hop_dong import HopDong
from app.models.phong import Phong
from app.models.dang_ky_dich_vu import DangKyDichVu
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc
from app.models.hoa_don import HoaDon

router = APIRouter()

@router.delete("/{ma_hop_dong}")
def delete_contract(ma_hop_dong: int, db: Session = Depends(get_db)):
    # 1. Tìm hợp đồng
    contract = db.query(HopDong).get(ma_hop_dong)
    if not contract:
        raise HTTPException(status_code=404, detail="Hợp đồng không tồn tại.")
    
    try:
        # 2. Cập nhật trạng thái Phòng về 'TRONG'
        phong = db.query(Phong).get(contract.MaPhong)
        if phong:
            phong.TrangThai = "TRONG"
            db.add(phong)

        # 3. Xóa các dữ liệu liên quan (để tránh lỗi khóa ngoại)
        # Xóa Đăng ký dịch vụ
        db.query(DangKyDichVu).filter(DangKyDichVu.MaHopDong == ma_hop_dong).delete()
        
        # Lưu ý: Nếu đã có Hóa đơn hoặc Chỉ số điện nước, bạn có thể chọn:
        # Cách A: Xóa hết (như code dưới đây - cẩn thận mất dữ liệu lịch sử)
        # Cách B: Chỉ chuyển trạng thái hợp đồng sang 'DA_KET_THUC' (Soft Delete) -> Khuyên dùng cho thực tế
        # Ở đây mình làm Cách A (Xóa cứng) theo yêu cầu của bạn để reset phòng.
        
        # Xóa chỉ số điện nước
        db.query(ChiSoDienNuoc).filter(ChiSoDienNuoc.MaHopDong == ma_hop_dong).delete()
        # Xóa hóa đơn (Nếu chưa thanh toán) - Cẩn thận chỗ này
        # db.query(HoaDon).filter(HoaDon.MaHopDong == ma_hop_dong).delete() 

        # 4. Xóa Hợp đồng
        db.delete(contract)
        
        db.commit()
        return {"message": f"Đã thanh lý hợp đồng #{ma_hop_dong} và trả phòng {phong.SoPhong} về trống."}

    except Exception as e:
        db.rollback()
        # Nếu lỗi do dính khóa ngoại (ví dụ đã có Hóa đơn không thể xóa), báo lỗi rõ ràng
        raise HTTPException(status_code=400, detail=f"Không thể xóa: Hợp đồng này đã có dữ liệu tài chính (Hóa đơn). {str(e)}")