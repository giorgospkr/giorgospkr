"""Run from the portfolio directory with Python 3.10+."""
import json
import sqlite3
import sys
from pathlib import Path

root = Path(__file__).parent
sys.path.extend(str(p) for p in root.iterdir() if p.is_dir())
from pipeline import ingest, funnel
from triage import triage
from model import simulate

lines = (root / "event-data-pipeline/events.jsonl").read_text().splitlines()
db = sqlite3.connect(":memory:")
assert ingest(db, lines) == [(4, "retry"), (9, "ID conflict"), (10, "unexpected schema")]
assert funnel(db) == (3, 2, 1)
ingest(db, lines)
assert funnel(db) == (3, 2, 1)
assert ingest(db, ["{"])[0][0] == 1

logs = (root / "cloud-support-lab/incident.jsonl").read_text().splitlines()
report = triage(list(map(json.loads, logs)))
assert report["server_errors"] == 3 and report["median_ms"] == 150
assert report["evidence"]["missing trace"] == ["r5"]
assert triage([])["median_ms"] is None

for close in range(16, 23):
    week = simulate(close)
    assert len(week) == 168
    assert all(r["controlled"] <= r["baseline"] for r in week)
    assert all(r["controlled"] for r in week if r["occupied"])
assert sum(r["controlled"] for r in simulate()) == 120
print("Pipeline, incident and lighting checks passed")
