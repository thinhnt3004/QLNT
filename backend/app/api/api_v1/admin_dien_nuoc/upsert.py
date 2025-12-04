from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
# Import Model
from app.models.chi_so_dien_nuoc import ChiSoDienNuoc
from app.models.hop_dong import HopDong
# Import Schema
from app.schemas.dien_nuoc_schema import ChiSoInput, ChiSoResponse

router = APIRouter()

@router.post("/ghi-so", response_model=ChiSoResponse)
def ghi_dien_nuoc(cs_in: ChiSoInput, db: Session = Depends(get_db)):
    # 1. Kiểm tra Hợp đồng có tồn tại không
    hd = db.query(HopDong).get(cs_in.MaHopDong)
    if not hd:
        raise HTTPException(status_code=404, detail="Hợp đồng không tồn tại")

    # 2. TỰ ĐỘNG TÌM CHỈ SỐ CŨ (Của tháng trước)
    # Logic: Nếu tháng hiện tại là 1, thì tháng trước là 12 năm ngoái
    thang_truoc = cs_in.Thang - 1
    nam_truoc = cs_in.Nam
    if thang_truoc == 0:
        thang_truoc = 12
        nam_truoc -= 1
        
    record_cu = db.query(ChiSoDienNuoc).filter(
        ChiSoDienNuoc.MaHopDong == cs_in.MaHopDong,
        ChiSoDienNuoc.Thang == thang_truoc,
        ChiSoDienNuoc.Nam == nam_truoc
    ).first()
    
    # Nếu tìm thấy thì lấy, không thì mặc định là 0
    dien_cu = record_cu.DienMoi if record_cu else 0
    nuoc_cu = record_cu.NuocMoi if record_cu else 0

    # 3. Validate: Số mới không được nhỏ hơn số cũ
    if cs_in.DienMoi < dien_cu:
        raise HTTPException(status_code=400, detail=f"Số điện mới ({cs_in.DienMoi}) nhỏ hơn số cũ ({dien_cu})!")
    if cs_in.NuocMoi < nuoc_cu:
        raise HTTPException(status_code=400, detail=f"Số nước mới ({cs_in.NuocMoi}) nhỏ hơn số cũ ({nuoc_cu})!")

    # 4. Kiểm tra xem Tháng này đã ghi chưa? (Nếu ghi rồi thì Update, chưa thì Insert)
    record_hien_tai = db.query(ChiSoDienNuoc).filter(
        ChiSoDienNuoc.MaHopDong == cs_in.MaHopDong,
        ChiSoDienNuoc.Thang == cs_in.Thang,
        ChiSoDienNuoc.Nam == cs_in.Nam
    ).first()

    if record_hien_tai:
        # UPDATE
        record_hien_tai.DienCu = dien_cu
        record_hien_tai.DienMoi = cs_in.DienMoi
        record_hien_tai.NuocCu = nuoc_cu
        record_hien_tai.NuocMoi = cs_in.NuocMoi
        db.commit()
        db.refresh(record_hien_tai)
        return record_hien_tai
    else:
        # INSERT
        new_record = ChiSoDienNuoc(
            MaHopDong=cs_in.MaHopDong,
            Thang=cs_in.Thang,
            Nam=cs_in.Nam,
            DienCu=dien_cu,
            DienMoi=cs_in.DienMoi,
            NuocCu=nuoc_cu,
            NuocMoi=cs_in.NuocMoi
        )
        db.add(new_record)
        db.commit()
        db.refresh(new_record)
        return new_record