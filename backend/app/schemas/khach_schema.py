from pydantic import BaseModel
from typing import Optional
from datetime import date

class KhachBase(BaseModel):
    HoTen: str
    CCCD: str
    SoDienThoai: str
    Email: Optional[str] = None 
    QueQuan: Optional[str] = None
    GioiTinh: Optional[str] = None
    NgaySinh: Optional[date] = None
    AnhCCCD: Optional[str] = None 
    NgayCapCCCD: Optional[date] = None
    AnhChanDung: Optional[str] = None
    AnhMatTruocCCCD: Optional[str] = None
    AnhMatSauCCCD: Optional[str] = None
    GhiChu: Optional[str] = None

class KhachCreate(KhachBase):
    MatKhau: str = "123456" 

class KhachResponse(KhachBase):
    MaKhach: int
    MaTaiKhoan: int
    
    class Config:
        from_attributes = True