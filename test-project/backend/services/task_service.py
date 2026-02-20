from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from backend.models.task import Task, TaskStatus, TaskPriority
from backend.services.notification_service import notify_task_assigned


async def create_task(
    db: AsyncSession, title: str, owner_id: int,
    description: str = "", priority: TaskPriority = TaskPriority.MEDIUM
) -> Task:
    task = Task(title=title, description=description, owner_id=owner_id, priority=priority)
    db.add(task)
    await db.commit()
    await db.refresh(task)
    await notify_task_assigned(task)
    return task


async def get_tasks(db: AsyncSession, owner_id: int, status: TaskStatus | None = None) -> list[Task]:
    query = select(Task).where(Task.owner_id == owner_id)
    if status:
        query = query.where(Task.status == status)
    result = await db.execute(query.order_by(Task.created_at.desc()))
    return list(result.scalars().all())


async def update_task_status(db: AsyncSession, task_id: int, owner_id: int, status: TaskStatus) -> Task | None:
    result = await db.execute(
        select(Task).where(Task.id == task_id, Task.owner_id == owner_id)
    )
    task = result.scalar_one_or_none()
    if task is None:
        return None
    task.status = status
    await db.commit()
    await db.refresh(task)
    return task


async def delete_task(db: AsyncSession, task_id: int, owner_id: int) -> bool:
    result = await db.execute(
        select(Task).where(Task.id == task_id, Task.owner_id == owner_id)
    )
    task = result.scalar_one_or_none()
    if task is None:
        return False
    await db.delete(task)
    await db.commit()
    return True
