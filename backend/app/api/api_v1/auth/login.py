# File: backend/app/api/api_v1/auth/login.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.tai_khoan import TaiKhoan
from app.schemas.auth_schema import LoginRequest, Token
from app.core.security import create_access_token

router = APIRouter()

@router.post("/login", response_model=Token)
def login_access_token(form_data: LoginRequest, db: Session = Depends(get_db)):
    # 1. Tìm user trong Database
    user = db.query(TaiKhoan).filter(TaiKhoan.TenDangNhap == form_data.username).first()
    
    # 2. Kiểm tra mật khẩu (So sánh trực tiếp vì chưa hash)
    if not user or user.MatKhau != form_data.password:
        raise HTTPException(status_code=400, detail="Tài khoản hoặc mật khẩu không đúng")
    
    # 3. Kiểm tra trạng thái
    if user.TrangThai == False:
        raise HTTPException(status_code=400, detail="Tài khoản đã bị khóa")

    # 4. Tạo Token
    access_token = create_access_token(
        data={"sub": str(user.MaTaiKhoan), "role": user.VaiTro}
    )
    
    # 5. Trả về kết quả (ĐÃ SỬA LỖI TẠI ĐÂY)
    return {
        "access_token": access_token, 
        "token_type": "bearer",
        "role": user.VaiTro,
        # Sửa: Dùng TenDangNhap thay vì HoTenHienThi (vì cột này đã bị xóa ở DB mới)
        "full_name": user.TenDangNhap 
    }