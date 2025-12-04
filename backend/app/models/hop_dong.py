from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class HopDong(Base):
    __tablename__ = "HopDong"
    MaHopDong = Column(Integer, primary_key=True, index=True)
    MaPhong = Column(Integer, ForeignKey("Phong.MaPhong"))
    MaKhach = Column(Integer, ForeignKey("KhachThue.MaKhach"))
    
    SoNguoiO = Column(Integer, default=1)
    GiaThueChot = Column(DECIMAL(18, 0))
    TienCoc = Column(DECIMAL(18, 0))
    NgayBatDau = Column(Date)
    NgayKetThuc = Column(Date, nullable=True)
    TrangThai = Column(String(20), default="DANG_HOAT_DONG")

    # Relationships
    phong = relationship("Phong", back_populates="hop_dongs")
    khach_thue = relationship("KhachThue")
    # Để lấy danh sách dịch vụ đã đăng ký
    dang_ky_dich_vu = relationship("DangKyDichVu", back_populates="hop_dong")