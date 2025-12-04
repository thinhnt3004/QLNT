from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, joinedload
from app.db.session import get_db
from app.models.hoa_don import HoaDon
from app.models.chi_tiet_hoa_don import ChiTietHoaDon
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc

router = APIRouter()

@router.get("/detail-hoa-don/{hoa_don_id}")
def get_hoa_don_chi_tiet(hoa_don_id: int, db: Session = Depends(get_db)):
    """
    Lấy chi tiết một hóa đơn đã lập (line items và chi tiết chỉ số điện nước).
    """
    hoa_don = db.query(HoaDon).filter(HoaDon.MaHoaDon == hoa_don_id).options(
        # Load chi tiết line items
        joinedload(HoaDon.chi_tiet),
        # Load Hợp đồng để lấy Thang/Nam
        joinedload(HoaDon.hop_dong)
    ).first()

    if not hoa_don:
        raise HTTPException(status_code=404, detail="Không tìm thấy hóa đơn này.")

    # Tìm chỉ số điện nước gốc (dựa trên MaHopDong, Thang, Nam)
    chi_so_goc = db.query(ChiSoDienNuoc).filter(
        ChiSoDienNuoc.MaHopDong == hoa_don.MaHopDong,
        ChiSoDienNuoc.Thang == hoa_don.Thang,
        ChiSoDienNuoc.Nam == hoa_don.Nam
    ).first()

    # Dữ liệu trả về (Kết hợp HoaDon, ChiTiet và Chỉ số)
    return {
        "hoa_don": hoa_don,
        "chi_tiet_items": hoa_don.chi_tiet,
        "chi_so_goc": chi_so_goc
    }