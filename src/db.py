import sqlite3

def get_connection(path="data/pipeline.db"):
    return sqlite3.connect(path)

def create_tables(conn):
    conn.execute("""
        CREATE TABLE IF NOT EXISTS pageviews (
            project    TEXT NOT NULL,
            article    TEXT NOT NULL,
            view_date  TEXT NOT NULL,
            access     TEXT NOT NULL,
            agent      TEXT NOT NULL,
            views      INTEGER NOT NULL,
            fetched_at TEXT NOT NULL,
            PRIMARY KEY (project, article, view_date, access, agent)
        )
    """)
    conn.commit()

if __name__ == "__main__":
    conn = get_connection()
    create_tables(conn)
    print("Table created")