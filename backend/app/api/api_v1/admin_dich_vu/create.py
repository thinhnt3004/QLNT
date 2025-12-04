from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.dich_vu import DichVu
from app.schemas.dich_vu_schema import DichVuCreate, DichVuResponse

router = APIRouter()

@router.post("/", response_model=DichVuResponse)
def tao_dich_vu(dv_in: DichVuCreate, db: Session = Depends(get_db)):
    dv = DichVu(
        TenDichVu=dv_in.TenDichVu,
        DonViTinh=dv_in.DonViTinh,
        DonGia=dv_in.DonGia
    )
    db.add(dv)
    db.commit()
    db.refresh(dv)
    return dv