#!/usr/bin/env python3
"""Rank students by their average topic score."""


def top_students(mongo_collection):
    """Return students with their average score in descending order."""
    pipeline = [
        {"$addFields": {"averageScore": {"$avg": "$topics.score"}}},
        {"$sort": {"averageScore": -1}}
    ]
    return list(mongo_collection.aggregate(pipeline))
