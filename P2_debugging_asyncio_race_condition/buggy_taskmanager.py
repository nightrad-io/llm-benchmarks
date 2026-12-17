import asyncio
import random

random.seed(7)


class TaskManager:
    def __init__(self):
        self._tasks: dict[str, asyncio.Task] = {}

    def spawn(self, task_id: str, coro):
        task = asyncio.ensure_future(coro)
        self._tasks[task_id] = task
        return task

    async def cancel_all(self):
        for task_id, task in self._tasks.items():
            if not task.done():
                task.cancel()
            await asyncio.sleep(0)


async def worker(task_id: str, manager: "TaskManager", delay: float):
    try:
        await asyncio.sleep(delay)
    except asyncio.CancelledError:
        pass
    finally:
        manager._tasks.pop(task_id, None)


async def main():
    manager = TaskManager()
    for i in range(40):
        delay = random.uniform(0, 0.01)
        manager.spawn(f"task_{i}", worker(f"task_{i}", manager, delay))
    await asyncio.sleep(0.002)
    await manager.cancel_all()
    await asyncio.sleep(0.02)
    print("Done.")


if __name__ == "__main__":
    asyncio.run(main())
