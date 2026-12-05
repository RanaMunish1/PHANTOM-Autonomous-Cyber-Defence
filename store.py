import os
from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row
from psycopg.types.json import Jsonb

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://phantom:phantom_local_only@localhost:5432/phantom")

@contextmanager
def connection():
    conn = psycopg.connect(DATABASE_URL, row_factory=dict_row)
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

def initialise():
    with connection() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS events (
            id BIGSERIAL PRIMARY KEY, source TEXT NOT NULL, event_type TEXT NOT NULL,
            severity INT NOT NULL CHECK (severity BETWEEN 0 AND 5), asset TEXT NOT NULL,
            principal TEXT NOT NULL, timestamp TIMESTAMPTZ NOT NULL, attributes JSONB NOT NULL
        )''')
        conn.execute('''CREATE INDEX IF NOT EXISTS events_scope_time
            ON events(asset, principal, timestamp)''')
        conn.execute('''CREATE TABLE IF NOT EXISTS alerts (
            id BIGSERIAL PRIMARY KEY, asset TEXT NOT NULL, principal TEXT NOT NULL,
            score INT NOT NULL, title TEXT NOT NULL, explanation TEXT NOT NULL,
            evidence_event_ids BIGINT[] NOT NULL, created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
        )''')

def insert_event(event):
    with connection() as conn:
        row = conn.execute('''INSERT INTO events
            (source,event_type,severity,asset,principal,timestamp,attributes)
            VALUES (%s,%s,%s,%s,%s,%s,%s) RETURNING *''',
            (event.source,event.event_type,event.severity,event.asset,event.principal,
             event.timestamp,Jsonb(event.attributes))).fetchone()
        return row

def recent_events(asset, principal, since):
    with connection() as conn:
        return conn.execute('''SELECT * FROM events WHERE asset=%s AND principal=%s
            AND timestamp >= %s ORDER BY timestamp ASC''',
            (asset,principal,since)).fetchall()

def insert_alert(asset, principal, score, title, explanation, ids):
    with connection() as conn:
        return conn.execute('''INSERT INTO alerts
            (asset,principal,score,title,explanation,evidence_event_ids)
            VALUES (%s,%s,%s,%s,%s,%s) RETURNING *''',
            (asset,principal,score,title,explanation,ids)).fetchone()

def list_alerts(limit=100):
    with connection() as conn:
        return conn.execute('SELECT * FROM alerts ORDER BY created_at DESC LIMIT %s',
                            (limit,)).fetchall()

def list_events(limit=100):
    with connection() as conn:
        return conn.execute('SELECT * FROM events ORDER BY timestamp DESC LIMIT %s',
                            (limit,)).fetchall()
