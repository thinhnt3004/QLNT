from sqlalchemy import Column, Integer, String, DECIMAL
from app.db.base_class import Base

class DichVu(Base):
    __tablename__ = "DichVu"
    MaDichVu = Column(Integer, primary_key=True, index=True)
    TenDichVu = Column(String(50))
    DonViTinh = Column(String(20))
    DonGia = Column(DECIMAL(18, 0))