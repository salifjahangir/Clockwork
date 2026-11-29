from datetime import date, timedelta

from core.db import connect
from core.repo import add_topic

conn = connect()
today = date.today()

add_topic(conn, "Photosynthesis", "Due today (day 7)", today - timedelta(days=7), 1)
add_topic(conn, "Osmosis", "Has overdue revisions", today - timedelta(days=10), 1)
add_topic(conn, "Mitosis", "All revisions in the future", today, 1)

print("Seeded 3 topics.")