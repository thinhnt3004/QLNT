from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db

# --- QUAN TRỌNG: IMPORT ĐẦY ĐỦ CÁC MODELS TỪ CÁC FILE RIÊNG LẺ ---
from app.models.hop_dong import HopDong
from app.models.dich_vu import DichVu
from app.models.dang_ky_dich_vu import DangKyDichVu
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc  # <--- Hay thiếu cái này
from app.models.hoa_don import HoaDon
from app.schemas.billing_schema import HoaDonPreview, ChiTietItem

router = APIRouter()

# Hàm Logic tính toán (Dùng chung cho cả Preview và Create)
def calculate_logic(ma_hop_dong: int, thang: int, nam: int, db: Session):
    # 1. Lấy Hợp Đồng
    hd = db.query(HopDong).get(ma_hop_dong)
    if not hd:
        raise HTTPException(status_code=404, detail="Hợp đồng không tồn tại.")

    # 2. Lấy Chỉ số (Vừa mới ghi xong)
    chiso = db.query(ChiSoDienNuoc).filter(
        ChiSoDienNuoc.MaHopDong == ma_hop_dong,
        ChiSoDienNuoc.Thang == thang,
        ChiSoDienNuoc.Nam == nam
    ).first()
    
    # Nếu chưa ghi điện nước, trả về cảnh báo (để biết đường mà ghi)
    if not chiso:
        # Vẫn cho tính tiền phòng, nhưng điện nước = 0
        pass 
    
    items = [] 
    tong_tien = 0.0 
    
    # 3. Tiền Phòng
    tien_phong = float(hd.GiaThueChot)
    items.append(ChiTietItem(
        TenKhoanThu=f"Tiền phòng T{thang}/{nam}",
        SoLuong=1,
        DonGia=tien_phong,
        ThanhTien=tien_phong
    ))
    tong_tien += tien_phong

    # 4. Tính Dịch vụ
    dich_vu_dang_ky = db.query(DangKyDichVu).filter(DangKyDichVu.MaHopDong == ma_hop_dong).all()
    
    for dk in dich_vu_dang_ky:
        dv = db.query(DichVu).get(dk.MaDichVu) 
        if not dv: continue

        thanh_tien_dv = 0.0
        so_luong = float(dk.SoLuong) 
        don_gia_float = float(dv.DonGia)
        ten_khoan_thu = dv.TenDichVu
        
        don_vi = dv.DonViTinh.upper().strip()

        # LOGIC ĐIỆN
        if don_vi == "KWH": 
            if chiso:
                so_luong = chiso.DienMoi - chiso.DienCu
                ten_khoan_thu = f"Tiền điện ({chiso.DienCu} -> {chiso.DienMoi})"
                thanh_tien_dv = so_luong * don_gia_float
            else:
                continue 

        # LOGIC NƯỚC
        elif don_vi == "KHOI" or don_vi == "M3": 
            if chiso:
                so_luong = chiso.NuocMoi - chiso.NuocCu
                ten_khoan_thu = f"Tiền nước ({chiso.NuocCu} -> {chiso.NuocMoi})"
                thanh_tien_dv = so_luong * don_gia_float
            else:
                continue

        # LOGIC ĐẦU NGƯỜI
        elif don_vi == "NGUOI": 
            so_luong = float(hd.SoNguoiO)
            thanh_tien_dv = so_luong * don_gia_float
            ten_khoan_thu = f"{dv.TenDichVu} ({int(so_luong)} người)"

        # LOGIC CỐ ĐỊNH
        else: 
            thanh_tien_dv = so_luong * don_gia_float

        if thanh_tien_dv > 0:
            tong_tien += thanh_tien_dv
            items.append(ChiTietItem(
                TenKhoanThu=ten_khoan_thu,
                SoLuong=int(so_luong),
                DonGia=don_gia_float,
                ThanhTien=thanh_tien_dv
            ))

    return {
        "MaHopDong": ma_hop_dong,
        "Thang": thang,
        "Nam": nam,
        "TongTien": tong_tien,
        "ChiTiet": items
    }

@router.get("/preview/{ma_hop_dong}", response_model=HoaDonPreview)
def xem_truoc_hoa_don(ma_hop_dong: int, thang: int, nam: int, db: Session = Depends(get_db)):
    return calculate_logic(ma_hop_dong, thang, nam, db)