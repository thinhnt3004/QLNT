from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class DangKyDichVu(Base):
    __tablename__ = "DangKyDichVu"
    MaDangKy = Column(Integer, primary_key=True, index=True)
    MaHopDong = Column(Integer, ForeignKey("HopDong.MaHopDong"))
    MaDichVu = Column(Integer, ForeignKey("DichVu.MaDichVu"))
    SoLuong = Column(Integer, default=1)

    hop_dong = relationship("HopDong", back_populates="dang_ky_dich_vu")
    dich_vu = relationship("DichVu")