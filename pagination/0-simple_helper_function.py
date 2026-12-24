#!/usr/bin/env python3
"""Calculate index ranges for simple pagination."""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for a one-based page."""
    start = (page - 1) * page_size
    return start, start + page_size
