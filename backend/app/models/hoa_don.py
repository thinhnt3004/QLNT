from sqlalchemy import Column, Integer, String, DECIMAL, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class HoaDon(Base):
    __tablename__ = "HoaDon"

    MaHoaDon = Column(Integer, primary_key=True, index=True)
    MaHopDong = Column(Integer, ForeignKey("HopDong.MaHopDong"))
    MaNguoiLap = Column(Integer, ForeignKey("TaiKhoan.MaTaiKhoan"), nullable=True)
    
    Thang = Column(Integer)
    Nam = Column(Integer)
    TongTien = Column(DECIMAL(18, 0))
    TrangThai = Column(String(30), default="CHUA_THANH_TOAN")
    NgayThanhToan = Column(DateTime, nullable=True)
    
    # Relationship
    hop_dong = relationship("HopDong")
    # Liên kết 1-N với bảng chi tiết
    chi_tiet = relationship("ChiTietHoaDon", back_populates="hoa_don")