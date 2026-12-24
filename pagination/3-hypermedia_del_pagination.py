#!/usr/bin/env python3
"""Paginate a dataset without skipping rows when earlier rows are deleted."""
import csv
from typing import Dict, List


class Server:
    """Load and index a dataset of popular baby names."""

    DATA_FILE = "Popular_Baby_Names.csv"

    def __init__(self) -> None:
        """Initialize the dataset and its stable index cache."""
        self.__dataset = None
        self.__indexed_dataset = None

    def dataset(self) -> List[List]:
        """Read and cache the CSV rows, excluding the header."""
        if self.__dataset is None:
            with open(self.DATA_FILE) as f:
                reader = csv.reader(f)
                dataset = [row for row in reader]
            self.__dataset = dataset[1:]
        return self.__dataset

    def indexed_dataset(self) -> Dict[int, List]:
        """Return the rows indexed by their original sorting position."""
        if self.__indexed_dataset is None:
            dataset = self.dataset()
            self.__indexed_dataset = {
                i: dataset[i] for i in range(len(dataset))
            }
        return self.__indexed_dataset

    def get_hyper_index(self, index: int = None,
                        page_size: int = 10) -> Dict:
        """Return a page using stable indexes and skip deleted rows."""
        dataset = self.indexed_dataset()
        if index is None:
            index = 0
        limit = len(self.dataset())
        assert type(index) is int and 0 <= index < limit
        assert type(page_size) is int and page_size > 0

        data = []
        current = index
        while current < limit and len(data) < page_size:
            if current in dataset:
                data.append(dataset[current])
            current += 1

        while current < limit and current not in dataset:
            current += 1

        return {
            "index": index,
            "data": data,
            "page_size": len(data),
            "next_index": current if current < limit else None
        }
