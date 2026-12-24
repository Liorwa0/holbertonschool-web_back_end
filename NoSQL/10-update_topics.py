#!/usr/bin/env python3
"""Update the topics of schools matching a name."""


def update_topics(mongo_collection, name, topics):
    """Replace the topics of all schools with the given name."""
    mongo_collection.update_many({"name": name}, {"$set": {"topics": topics}})
