from pydantic import BaseModel
from typing import List, Optional

# Một dòng chi tiết (Ví dụ: Tiền điện: 500k)
class ChiTietItem(BaseModel):
    TenKhoanThu: str
    SoLuong: int
    DonGia: float
    ThanhTien: float

# Hóa đơn nháp (Preview)
class HoaDonPreview(BaseModel):
    MaHopDong: int
    Thang: int
    Nam: int
    TongTien: float
    ChiTiet: List[ChiTietItem]

# Dữ liệu để tạo hóa đơn thật
class HoaDonCreate(BaseModel):
    MaHopDong: int
    Thang: int
    Nam: int