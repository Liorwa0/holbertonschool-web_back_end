# Pagination

This project demonstrates three approaches to paginating a dataset in Python 3.9.

| File | Purpose |
| --- | --- |
| `0-simple_helper_function.py` | Calculate the start and end indexes for a page. |
| `1-simple_pagination.py` | Return a page of CSV data. |
| `2-hypermedia_pagination.py` | Return a page with navigation metadata. |
| `3-hypermedia_del_pagination.py` | Use stable indexes to skip deleted records. |

## Setup

Use the `Popular_Baby_Names.csv` file provided with the Holberton project and place it in this directory. The first CSV row is treated as a header.

## Usage

Run Python 3.9 from this directory:

```python
Server = __import__('2-hypermedia_pagination').Server
server = Server()
print(server.get_hyper(1, 2))
```

Page numbers start at 1. Deletion-resilient indexes start at 0. The end index in a slice is exclusive.
