from fastapi import APIRouter
from . import create,list,delete
router = APIRouter()
router.include_router(create.router)
router.include_router(list.router)
router.include_router(delete.router)