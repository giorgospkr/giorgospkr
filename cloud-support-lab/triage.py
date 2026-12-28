"""Correlate synthetic edge and service logs without printing request payloads."""
import json
from pathlib import Path
from statistics import median


def triage(records):
    edge = [r for r in records if r["source"] == "gateway"]
    services = {r["id"]: r for r in records if r["source"] == "orders"}
    failures = [r for r in edge if r["status"] >= 500]
    causes = {}
    for request in failures:
        service = services.get(request["id"])
        evidence = service.get("error", "unknown") if service else "missing trace"
        causes.setdefault(evidence, []).append(request["id"])
    return {
        "requests": len(edge),
        "server_errors": len(failures),
        "client_errors": sum(400 <= r["status"] < 500 for r in edge),
        "median_ms": median(r["ms"] for r in edge) if edge else None,
        "evidence": causes,
    }


if __name__ == "__main__":
    with Path(__file__).with_name("incident.jsonl").open() as logs:
        print(json.dumps(triage([json.loads(line) for line in logs]), indent=2))
