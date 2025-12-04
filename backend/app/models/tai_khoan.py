from sqlalchemy import Column, Integer, String, Boolean
from app.db.base_class import Base

class TaiKhoan(Base):
    __tablename__ = "TaiKhoan"
    MaTaiKhoan = Column(Integer, primary_key=True, index=True)
    TenDangNhap = Column(String(50), unique=True, nullable=False)
    MatKhau = Column(String(100), nullable=False)
    VaiTro = Column(String(20), default="KHACH")
    TrangThai = Column(Boolean, default=True)