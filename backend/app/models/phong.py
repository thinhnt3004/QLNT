from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class Phong(Base):
    __tablename__ = "Phong"

    MaPhong = Column(Integer, primary_key=True, index=True)
    SoPhong = Column(String(20), unique=True)
    Tang = Column(Integer)
    TrangThai = Column(String(20), default="TRONG")
    
    # Khóa ngoại trỏ sang bảng LoaiPhong
    MaLoaiPhong = Column(Integer, ForeignKey("LoaiPhong.MaLoaiPhong"))

    # Relationship để truy xuất thông tin loại phòng (vd: phong.loai_phong.TenLoai)
    loai_phong = relationship("LoaiPhong")
    
    # Relationship ngược với Hợp đồng
    hop_dongs = relationship("HopDong", back_populates="phong")