import redis.asyncio as redis
from backend.config.settings import get_settings
from backend.models.task import Task

_redis_client = None


async def get_redis():
    global _redis_client
    if _redis_client is None:
        settings = get_settings()
        _redis_client = redis.from_url(settings.redis_url)
    return _redis_client


async def notify_task_assigned(task: Task):
    client = await get_redis()
    await client.publish(
        f"user:{task.owner_id}:notifications",
        f"New task assigned: {task.title}"
    )


async def notify_task_completed(task: Task):
    client = await get_redis()
    await client.publish(
        f"user:{task.owner_id}:notifications",
        f"Task completed: {task.title}"
    )
