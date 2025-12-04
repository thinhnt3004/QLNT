from pydantic import BaseModel

# Dữ liệu gửi lên (Input)
class ChiSoInput(BaseModel):
    MaHopDong: int
    Thang: int
    Nam: int
    DienMoi: int
    NuocMoi: int

# Dữ liệu trả về (Output - Kèm số cũ để đối chiếu)
class ChiSoResponse(BaseModel):
    MaGhi: int
    MaHopDong: int
    Thang: int
    Nam: int
    DienCu: int
    DienMoi: int
    NuocCu: int
    NuocMoi: int

    class Config:
        from_attributes = True