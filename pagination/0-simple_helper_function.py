#!/usr/bin/env python3
"""
Simple helper function for pagination index ranges.
"""
from typing import Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return a (start_index, end_index) tuple for 1-indexed pagination."""
    start_index = (page - 1) * page_size
    end_index = start_index + page_size
    return (start_index, end_index)
i
