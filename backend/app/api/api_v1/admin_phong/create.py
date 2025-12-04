from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.phong import Phong
from app.schemas.phong_schema import PhongCreate, PhongResponse

router = APIRouter()

@router.post("/", response_model=PhongResponse)
def tao_phong(phong_in: PhongCreate, db: Session = Depends(get_db)):
    
    if db.query(Phong).filter(Phong.SoPhong == phong_in.SoPhong).first():
        raise HTTPException(status_code=400, detail="Số phòng này đã tồn tại!")

    new_phong = Phong(
        SoPhong=phong_in.SoPhong,
        Tang=phong_in.Tang,
        MaLoaiPhong=phong_in.MaLoaiPhong,
        TrangThai="TRONG"
    )
    db.add(new_phong)
    db.commit()
    db.refresh(new_phong)
    return new_phong