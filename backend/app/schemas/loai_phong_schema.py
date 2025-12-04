# File: backend/app/schemas/loai_phong_schema.py
from pydantic import BaseModel

# Schema cơ bản
class LoaiPhongBase(BaseModel):
    TenLoai: str
    GiaNiemYet: float

# Schema trả về (Có thêm ID) -> ĐÂY LÀ CLASS MÀ BẠN ĐANG THIẾU
class LoaiPhongResponse(LoaiPhongBase):
    MaLoaiPhong: int
    
    class Config:
        from_attributes = True