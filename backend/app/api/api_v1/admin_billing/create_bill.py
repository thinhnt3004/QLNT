from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.hoa_don import HoaDon
from app.models.chi_tiet_hoa_don import ChiTietHoaDon
from app.schemas.billing_schema import HoaDonCreate
from .calculate import calculate_bill_logic

router = APIRouter()

@router.post("/create")
def create_bill(bill_in: HoaDonCreate, db: Session = Depends(get_db)):
    # 1. Check trùng
    exist = db.query(HoaDon).filter(
        HoaDon.MaHopDong == bill_in.MaHopDong,
        HoaDon.Thang == bill_in.Thang,
        HoaDon.Nam == bill_in.Nam
    ).first()
    if exist:
        raise HTTPException(400, detail="Hóa đơn tháng này đã được lập rồi!")

    try:
        # 2. Tính toán lại để lấy số liệu chính xác
        data = calculate_bill_logic(bill_in.MaHopDong, bill_in.Thang, bill_in.Nam, db)

        # 3. Lưu HoaDon
        new_bill = HoaDon(
            MaHopDong=bill_in.MaHopDong,
            Thang=bill_in.Thang,
            Nam=bill_in.Nam,
            TongTien=data["TongTien"],
            TrangThai="CHUA_THANH_TOAN"
        )
        db.add(new_bill)
        db.flush() # Lấy ID

        # 4. Lưu ChiTiet
        for item in data["ChiTiet"]:
            detail = ChiTietHoaDon(
                MaHoaDon=new_bill.MaHoaDon,
                TenKhoanThu=item.TenKhoanThu,
                SoLuong=item.SoLuong,
                DonGia=item.DonGia,
                ThanhTien=item.ThanhTien
            )
            db.add(detail)
        
        db.commit()
        return {"message": "Thành công", "MaHoaDon": new_bill.MaHoaDon}

    except Exception as e:
        db.rollback()
        raise HTTPException(500, detail=str(e))