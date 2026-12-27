# NoSQL

This project uses MongoDB 4.4 and PyMongo 4.8 to practice working with document databases.

## Tasks

- `0-list_databases`: List databases.
- `1-use_or_create_database`: Select a database.
- `2-insert`: Insert a school document.
- `3-all`: List all school documents.
- `4-match`: Find matching schools.
- `5-count`: Count school documents.
- `6-update`: Update the school address.
- `7-delete`: Delete matching schools.
- `8-all.py`: List documents in Python.
- `9-insert_school.py`: Insert a school in Python.
- `10-update_topics.py`: Update school topics.
- `11-schools_by_topic.py`: Find schools by topic.
- `12-log_stats.py`: Display Nginx log statistics.
- `100-find`: Find schools with names starting with Holberton.
- `101-students.py`: Rank students by average score.
- `102-log_stats.py`: Display log statistics and the ten most frequent IPs.

## Usage

Run a MongoDB command file using the legacy Mongo shell:

```bash
cat 2-insert | mongo my_db
```

Run the log statistics script after restoring the sample dump into MongoDB:

```bash
python3 12-log_stats.py
```
