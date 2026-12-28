"""Generate hourly synthetic meter readings and an offline dashboard."""
import json
from pathlib import Path
from random import Random


def simulate(close=19, seed=7):
    rng = Random(seed)
    rows = []
    for day in range(7):
        for hour in range(24):
            occupied = day < 5 and 8 <= hour < 18 and rng.random() < .85
            baseline = day < 5 and 7 <= hour < 22
            enabled = baseline and (occupied or hour < close)
            rows.append(dict(day=day, hour=hour, occupied=occupied,
                             baseline=2 if baseline else 0, controlled=2 if enabled else 0))
    return rows


if __name__ == "__main__":
    root = Path(__file__).parent
    template = (root / "template.html").read_text()
    data = {str(h): simulate(h) for h in range(16, 23)}
    (root / "dashboard.html").write_text(template.replace("/*DATA*/", json.dumps(data)))
    print("Open dashboard.html in your browser")
