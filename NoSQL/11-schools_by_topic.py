#!/usr/bin/env python3
"""Find schools that teach a given topic."""


def schools_by_topic(mongo_collection, topic):
    """Return the schools whose topics include the given topic."""
    return list(mongo_collection.find({"topics": topic}))
