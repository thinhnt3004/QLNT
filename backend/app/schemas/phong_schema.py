from pydantic import BaseModel
from typing import Optional

# Base chứa các trường chung
class PhongBase(BaseModel):
    SoPhong: str
    Tang: int
    MaLoaiPhong: int

class PhongCreate(PhongBase):
    pass
class PhongUpdate(BaseModel):
    SoPhong: Optional[str] = None
    Tang: Optional[int] = None
    TrangThai: Optional[str] = None
    MaLoaiPhong: Optional[int] = None
class PhongResponse(PhongBase):
    MaPhong: int
    TrangThai: str

    class Config:
        from_attributes = True 