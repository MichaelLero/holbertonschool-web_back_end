#!/usr/bin/env python3
"""Run several asyncio Tasks concurrently and collect their delays."""
import asyncio
from typing import List

task_wait_random = __import__('3-tasks').task_wait_random


async def task_wait_n(n: int, max_delay: int) -> List[float]:
    """Spawn task_wait_random n times and return the delays in ascending order.

    Args:
        n: how many tasks to create.
        max_delay: the maximum delay passed to each task.

    Returns:
        A list of the delays, in the order the tasks finished.
    """
    tasks = [task_wait_random(max_delay) for _ in range(n)]
    delays = []

    for finished in asyncio.as_completed(tasks):
        delay = await finished
        delays.append(delay)

    return delays
