from sqlalchemy import Column, Integer, String, DECIMAL
from app.db.base_class import Base

class LoaiPhong(Base):
    __tablename__ = "LoaiPhong"

    MaLoaiPhong = Column(Integer, primary_key=True, index=True)
    TenLoai = Column(String(50))
    GiaNiemYet = Column(DECIMAL(18, 0))