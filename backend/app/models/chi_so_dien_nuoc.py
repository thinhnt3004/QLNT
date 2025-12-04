from sqlalchemy import Column, Integer, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base_class import Base

class ChiSoDienNuoc(Base):
    __tablename__ = "ChiSoDienNuoc"

    MaGhi = Column(Integer, primary_key=True, index=True)
    MaHopDong = Column(Integer, ForeignKey("HopDong.MaHopDong"))
    # Thêm trường này nếu trong SQL có, để track ai là người ghi
    
    Thang = Column(Integer)
    Nam = Column(Integer)
    DienCu = Column(Integer)
    DienMoi = Column(Integer)
    NuocCu = Column(Integer)
    NuocMoi = Column(Integer)
    
    # Relationship
    hop_dong = relationship("HopDong")