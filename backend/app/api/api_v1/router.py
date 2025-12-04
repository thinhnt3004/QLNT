# File: backend/app/api/api_v1/router.py
from fastapi import APIRouter
from app.api.api_v1.auth import login
from app.api.api_v1 import admin_phong
from app.api.api_v1 import admin_khach
from app.api.api_v1 import admin_hop_dong
from app.api.api_v1 import admin_dien_nuoc # <--- Mới
from app.api.api_v1 import admin_billing
from app.api.api_v1 import admin_dich_vu
from app.api.api_v1 import admin_loai_phong
api_router = APIRouter()

# Gom API Login vào router tổng
api_router.include_router(login.router, prefix="/auth", tags=["Authentication"])

api_router.include_router(admin_phong.router, prefix="/admin/phong", tags=["Quản Lý Phòng"])
api_router.include_router(admin_khach.router, prefix="/admin/khach", tags=["Quản Lý Khách"])
api_router.include_router(admin_hop_dong.router, prefix="/admin/hop-dong", tags=["Quản Lý Hợp Đồng"])
api_router.include_router(admin_dien_nuoc.router, prefix="/admin/dien-nuoc", tags=["Quản Lý Điện Nước"])
api_router.include_router(admin_billing.router, prefix="/admin/billing", tags=["Quản Lý Thu Chi"])
api_router.include_router(admin_dich_vu.router, prefix="/admin/dich-vu", tags=["Quản Lý Dịch Vụ"])
api_router.include_router(admin_loai_phong.router, prefix="/admin/loai-phong", tags=["Quản Lý Loại Phòng"])
