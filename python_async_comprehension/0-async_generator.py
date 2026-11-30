#!/usr/bin/env python3
"""This module defines an asynchronous generator that yields random numbers.

It shows how to combine the asyncio module with the yield keyword to
produce values over time without blocking the program.
"""
import asyncio
import random
from typing import AsyncGenerator


async def async_generator() -> AsyncGenerator[float, None]:
    """Asynchronously yield ten random floats between 0 and 10.

    The generator loops ten times. On each pass it waits one second
    without blocking the event loop, then yields a random float between
    0 and 10 generated with the random module.
    """
    for _ in range(10):
        await asyncio.sleep(1)
        yield random.uniform(0, 10)
