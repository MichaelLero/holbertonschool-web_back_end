#!/usr/bin/env python3
"""Run several coroutines concurrently and collect their delays."""
import asyncio
from typing import List

wait_random = __import__('0-basic_async_syntax').wait_random


async def wait_n(n: int, max_delay: int) -> List[float]:
    """Spawn wait_random n times and return the delays in ascending order.

    Args:
        n: how many times to run wait_random.
        max_delay: the maximum delay passed to each wait_random call.

    Returns:
        A list of the delays, in the order the coroutines finished.
    """
    coroutines = [wait_random(max_delay) for _ in range(n)]
    delays = []

    for finished in asyncio.as_completed(coroutines):
        delay = await finished
        delays.append(delay)

    return delays
