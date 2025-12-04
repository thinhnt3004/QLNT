from fastapi import APIRouter

from . import calculate, collect, list_hoa_don, detail_hoa_don
router = APIRouter()
router.include_router(calculate.router)
router.include_router(collect.router)
router.include_router(list_hoa_don.router)
router.include_router(detail_hoa_don.router)