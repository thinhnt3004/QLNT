from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class KhachThue(Base):
    __tablename__ = "KhachThue"
    MaKhach = Column(Integer, primary_key=True, index=True)
    MaTaiKhoan = Column(Integer, ForeignKey("TaiKhoan.MaTaiKhoan"), unique=True)
    
    HoTen = Column(String(100), nullable=False)
    CCCD = Column(String(20), unique=True)
    SoDienThoai = Column(String(15))
    Email = Column(String(100))
    QueQuan = Column(String(200))
    
    # Các trường cho Form nhập liệu xịn
    GioiTinh = Column(String(10))
    NgaySinh = Column(Date)
    NgayCapCCCD = Column(Date)
    AnhChanDung = Column(String)     # Base64
    AnhMatTruocCCCD = Column(String) # Base64
    AnhMatSauCCCD = Column(String)   # Base64
    GhiChu = Column(Text)

    tai_khoan = relationship("TaiKhoan")