#!/usr/bin/env python3
"""Create an asyncio Task from the wait_random coroutine."""
import asyncio

wait_random = __import__('0-basic_async_syntax').wait_random


def task_wait_random(max_delay: int) -> asyncio.Task:
    """Return an asyncio.Task that runs wait_random(max_delay).

    Args:
        max_delay: the maximum delay passed to wait_random.

    Returns:
        An asyncio.Task wrapping the wait_random coroutine.
    """
    return asyncio.create_task(wait_random(max_delay))
