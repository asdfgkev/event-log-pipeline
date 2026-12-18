from datetime import datetime, timezone

from db import create_tables, get_connection
from fetch_wikipedia import fetch_daily_views

TOPICS = ["Cryptography", "Machine_learning", "Agent_harness"]  # your exact article titles

def to_row(item, fetched_at):
    view_date = datetime.strptime(item["timestamp"][:8], "%Y%m%d").date().isoformat()
    return (
         item["project"],
        item["article"],
        view_date,
        item["access"],
        item["agent"],
        item["views"],
        fetched_at,
    )

def load_topic(conn, title, start, end):
    fetched_at = datetime.now(timezone.utc).isoformat()
    items = fetch_daily_views(title, start, end)
    rows = [to_row(item, fetched_at) for item in items]
    conn.executemany(
        "INSERT INTO pageviews VALUES (?, ?, ?, ?, ?, ?, ?)",
        rows,
    )
    conn.commit()
    return len(rows)

if __name__ == "__main__":
    conn = get_connection()
    create_tables(conn)
    for title in TOPICS:
        count = load_topic(conn, title, "20261101", "20261130")
        print(title, count)