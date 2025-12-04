from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.hop_dong import HopDong
from app.models.phong import Phong
from app.models.dang_ky_dich_vu import DangKyDichVu
from app.schemas.hop_dong_schema import HopDongCreate, HopDongResponse

router = APIRouter()

@router.post("/", response_model=HopDongResponse)
def create_hop_dong(hd_in: HopDongCreate, db: Session = Depends(get_db)):
    # 1. Kiểm tra Phòng có trống không?
    phong = db.query(Phong).get(hd_in.MaPhong)
    if not phong:
        raise HTTPException(status_code=404, detail="Phòng không tồn tại")
    if phong.TrangThai != "TRONG":
        raise HTTPException(status_code=400, detail=f"Phòng {phong.SoPhong} đang có người ở!")

    try:
        # 2. BẮT ĐẦU TRANSACTION
        
        # A. Tạo Hợp Đồng (Bảng 1)
        new_hd = HopDong(
            MaPhong=hd_in.MaPhong,
            MaKhach=hd_in.MaKhach,
            SoNguoiO=hd_in.SoNguoiO,
            GiaThueChot=hd_in.GiaThueChot,
            TienCoc=hd_in.TienCoc,
            NgayBatDau=hd_in.NgayBatDau,
            NgayKetThuc=hd_in.NgayKetThuc,
            TrangThai="DANG_HOAT_DONG"
        )
        db.add(new_hd)
        db.flush()

       
        for dv in hd_in.DichVuDangKy:
            new_dk = DangKyDichVu(
                MaHopDong=new_hd.MaHopDong,
                MaDichVu=dv.MaDichVu,
                SoLuong=dv.SoLuong
            )
            db.add(new_dk)

       
        phong.TrangThai = "DANG_O"
        db.add(phong)

    
        db.commit()
        db.refresh(new_hd)
        return new_hd

    except Exception as e:
        db.rollback() 
        print(f"Lỗi tạo HĐ: {str(e)}")
        raise HTTPException(status_code=500, detail="Lỗi hệ thống khi tạo hợp đồng.")