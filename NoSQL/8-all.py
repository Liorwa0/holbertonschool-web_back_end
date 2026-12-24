#!/usr/bin/env python3
"""List all documents in a MongoDB collection."""


def list_all(mongo_collection):
    """Return the collection documents as a list."""
    return list(mongo_collection.find())
