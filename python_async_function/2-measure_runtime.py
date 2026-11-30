#!/usr/bin/env python3
"""Measure the average runtime per coroutine of wait_n."""
import asyncio
import time

wait_n = __import__('1-concurrent_coroutines').wait_n


def measure_time(n: int, max_delay: int) -> float:
    """Return the average time per coroutine for wait_n(n, max_delay).

    Args:
        n: how many coroutines wait_n should spawn.
        max_delay: the maximum delay for each coroutine.

    Returns:
        The total elapsed time divided by n, as a float.
    """
    start = time.time()
    asyncio.run(wait_n(n, max_delay))
    end = time.time()

    total_time = end - start
    return total_time / n
