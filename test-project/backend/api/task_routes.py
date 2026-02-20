from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from backend.config.database import get_db
from backend.api.deps import get_current_user
from backend.models.user import User
from backend.models.task import TaskStatus, TaskPriority
from backend.services.task_service import create_task, get_tasks, update_task_status, delete_task

router = APIRouter()


class CreateTaskRequest(BaseModel):
    title: str
    description: str = ""
    priority: TaskPriority = TaskPriority.MEDIUM


class UpdateStatusRequest(BaseModel):
    status: TaskStatus


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create(
    body: CreateTaskRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    task = await create_task(db, body.title, user.id, body.description, body.priority)
    return {"id": task.id, "title": task.title, "status": task.status.value}


@router.get("/")
async def list_tasks(
    status_filter: TaskStatus | None = None,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    tasks = await get_tasks(db, user.id, status_filter)
    return [{"id": t.id, "title": t.title, "status": t.status.value, "priority": t.priority.value} for t in tasks]


@router.patch("/{task_id}/status")
async def change_status(
    task_id: int,
    body: UpdateStatusRequest,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    task = await update_task_status(db, task_id, user.id, body.status)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
    return {"id": task.id, "title": task.title, "status": task.status.value}


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove(
    task_id: int,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    deleted = await delete_task(db, task_id, user.id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Task not found")
