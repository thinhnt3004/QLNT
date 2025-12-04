# File: backend/app/api/deps.py
from typing import Generator, Optional
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from app.core import security
from app.db.session import get_db
from app.models.tai_khoan import TaiKhoan

# Chỉ định đường dẫn API dùng để lấy token (Login)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

def get_current_user(
    db: Session = Depends(get_db),
    token: str = Depends(oauth2_scheme)
) -> TaiKhoan:
    """
    Hàm này sẽ:
    1. Lấy Token từ Header của Request.
    2. Giải mã Token để lấy ID user.
    3. Tìm user trong Database.
    4. Nếu tìm thấy -> Trả về User. Nếu không -> Báo lỗi 401.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Giải mã Token
        payload = jwt.decode(token, security.SECRET_KEY, algorithms=[security.ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    
    # Tìm user trong DB
    user = db.query(TaiKhoan).filter(TaiKhoan.MaTaiKhoan == int(user_id)).first()
    if user is None:
        raise credentials_exception
        
    return user