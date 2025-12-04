from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class ChiTietHoaDon(Base):
    __tablename__ = "ChiTietHoaDon"

    MaChiTiet = Column(Integer, primary_key=True, index=True)
    MaHoaDon = Column(Integer, ForeignKey("HoaDon.MaHoaDon"))
    MaDichVu = Column(Integer, ForeignKey("DichVu.MaDichVu"), nullable=True)
    
    TenKhoanThu = Column(String(100))
    SoLuong = Column(Integer)
    DonGia = Column(DECIMAL(18, 0))
    ThanhTien = Column(DECIMAL(18, 0))
    
    # Relationship ngược về Hóa đơn
    hoa_don = relationship("HoaDon", back_populates="chi_tiet")
    dich_vu = relationship("DichVu")