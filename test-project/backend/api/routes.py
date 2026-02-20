from fastapi import APIRouter
from backend.api.auth_routes import router as auth_router
from backend.api.task_routes import router as task_router

router = APIRouter()
router.include_router(auth_router, prefix="/auth", tags=["auth"])
router.include_router(task_router, prefix="/tasks", tags=["tasks"])
