# File: backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.api_v1.router import api_router
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

# Cấu hình CORS (Để Frontend gọi được API)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # Cho phép tất cả (Để test cho dễ)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Kết nối Router API vào App
app.include_router(api_router, prefix="/api/v1")

# Một API test nhỏ để biết server đang chạy
@app.get("/")
def root():
    return {"message": "Welcome to E-Motel API"}

