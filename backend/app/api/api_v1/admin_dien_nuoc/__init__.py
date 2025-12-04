from fastapi import APIRouter
from . import upsert, list_history, delete

router = APIRouter()
router.include_router(upsert.router)
router.include_router(list_history.router)
router.include_router(delete.router)