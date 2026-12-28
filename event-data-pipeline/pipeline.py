"""Replay a synthetic storefront incident. Python 3.10+, standard library."""
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).parent
STAGES = ("search", "click", "purchase")


def ingest(db, lines):
    db.execute("CREATE TABLE IF NOT EXISTS events(id TEXT PRIMARY KEY, session TEXT, stage TEXT, tick INTEGER)")
    audit = []
    with db:
        for number, line in enumerate(lines, 1):
            try:
                event = json.loads(line)
                fields = ("id", "session", "stage", "tick")
                if not isinstance(event, dict) or set(event) != set(fields):
                    raise ValueError("unexpected schema")
                key, session, stage, tick = (event[f] for f in fields)
                if not all(isinstance(s, str) and s.strip() for s in (key, session, stage)):
                    raise ValueError("invalid identifiers")
                if stage not in STAGES or type(tick) is not int or not 0 <= tick < 2**63:
                    raise ValueError("invalid stage or time")
            except ValueError as exc:
                audit.append((number, str(exc)))
                continue
            row = (key, session, stage, tick)
            if not db.execute("INSERT OR IGNORE INTO events VALUES(?,?,?,?)", row).rowcount:
                first = db.execute("SELECT * FROM events WHERE id=?", (key,)).fetchone()
                audit.append((number, "retry" if first == row else "ID conflict"))
    return audit


def funnel(db):
    return db.execute((HERE / "funnel.sql").read_text()).fetchone()


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    print("Exceptions by input line", ingest(conn, (HERE / "events.jsonl").read_text().splitlines()))
    print("Sessions reaching each step", dict(zip(STAGES, funnel(conn))))
