from pydantic import BaseModel
from typing import Optional

class DichVuBase(BaseModel):
    TenDichVu: str
    DonViTinh: str
    DonGia: float

class DichVuCreate(DichVuBase):
    pass

class DichVuResponse(DichVuBase):
    MaDichVu: int

    class Config:
        from_attributes = True