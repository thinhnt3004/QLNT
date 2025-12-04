from fastapi import APIRouter
from . import list, create, details

router = APIRouter()

# Gom 2 file con vào chung 1 router lớn của Module Phòng
router.include_router(list.router)
router.include_router(create.router)
router.include_router(details.router)