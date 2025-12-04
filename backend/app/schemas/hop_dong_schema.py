from pydantic import BaseModel
from typing import List, Optional
from datetime import date

# Schema con: Chi tiết 1 dịch vụ đăng ký
class DichVuDangKyItem(BaseModel):
    MaDichVu: int
    SoLuong: int = 1

# Schema cha: Hợp đồng
class HopDongCreate(BaseModel):
    MaPhong: int
    MaKhach: int
    SoNguoiO: int = 1
    GiaThueChot: float
    TienCoc: float = 0
    NgayBatDau: date
    NgayKetThuc: Optional[date] = None
    
    # Danh sách dịch vụ đi kèm
    DichVuDangKy: List[DichVuDangKyItem] = []

class HopDongResponse(BaseModel):
    MaHopDong: int
    class Config:
        from_attributes = True