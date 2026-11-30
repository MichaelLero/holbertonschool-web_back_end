#!/usr/bin/env python3
"""This module defines a coroutine that uses an asynchronous comprehension.

It collects the values produced by the async_generator coroutine from the
previous task into a single list.
"""
from typing import List

async_generator = __import__('0-async_generator').async_generator


async def async_comprehension() -> List[float]:
    """Collect ten random numbers from async_generator and return them.

    The coroutine uses an asynchronous comprehension to loop over the
    async_generator coroutine, and returns the resulting list of ten
    random floats between 0 and 10.
    """
    return [number async for number in async_generator()]
