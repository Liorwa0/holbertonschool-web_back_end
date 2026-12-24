#!/usr/bin/env python3
"""Insert a new school document into a MongoDB collection."""


def insert_school(mongo_collection, **kwargs):
    """Insert a document and return its new ID."""
    return mongo_collection.insert_one(kwargs).inserted_id
