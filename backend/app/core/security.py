# File: backend/app/core/security.py
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt

# Khóa bí mật để ký Token (Trong thực tế nên để trong .env)
SECRET_KEY = "chuoi-bi-mat-sieu-kho-doan-cua-du-an-emotel"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 # Token sống 1 ngày

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Thêm thời gian hết hạn vào token
    to_encode.update({"exp": expire})
    
    # Tạo JWT Token
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt