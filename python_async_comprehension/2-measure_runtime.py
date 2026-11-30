#!/usr/bin/env python3
"""This module measures the runtime of several parallel async comprehensions.

It runs the async_comprehension coroutine four times at once and reports
how long the whole group took to finish.
"""
import asyncio
import time

async_comprehension = __import__('1-async_comprehension').async_comprehension


async def measure_runtime() -> float:
    """Run async_comprehension four times in parallel and return the runtime.

    The coroutine starts four async_comprehension calls together with
    asyncio.gather, waits for all of them to finish, and returns the total
    elapsed time in seconds as a float.
    """
    start = time.perf_counter()
    await asyncio.gather(
        async_comprehension(),
        async_comprehension(),
        async_comprehension(),
        async_comprehension(),
    )
    end = time.perf_counter()
    return end - start
