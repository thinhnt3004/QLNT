from fastapi import APIRouter
from . import list, create

router = APIRouter()
router.include_router(list.router)
router.include_router(create.router)