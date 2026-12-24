#!/usr/bin/env python3
"""Paginate a dataset of popular baby names."""
import csv
from typing import List, Tuple


def index_range(page: int, page_size: int) -> Tuple[int, int]:
    """Return the start and end indexes for a one-based page."""
    start = (page - 1) * page_size
    return start, start + page_size


class Server:
    """Load and paginate a dataset of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the cached dataset."""
        self.__dataset = None

    def dataset(self) -> List[List]:
        """Read and cache the CSV rows, excluding the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]
        return self.__dataset

    def get_page(self, page: int = 1,
                 page_size: int = 10) -> List[List]:
        """Return the requested page, or an empty list if out of range."""
        assert type(page) is int and page > 0
        assert type(page_size) is int and page_size > 0
        start, end = index_range(page, page_size)
        return self.dataset()[start:end]
