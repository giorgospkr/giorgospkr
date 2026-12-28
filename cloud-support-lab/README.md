# Incident lab · checkout timeouts

Run `python triage.py` here with Python 3.10+. This local simulation uses [synthetic logs](incident.jsonl) from a gateway and an order service. No AWS credentials or network access required.

**Question** — Should support tell the merchant to retry all failed orders?

Five gateway requests include three 5xx responses and one 422. IDs r2 and r4 both show a five-second gateway timeout and a service-side database pool wait timeout. The 502 on r5 has no matching service record. A median of 150 ms hides the slow tail.

1. Check pool utilization, connection waits, slow queries and recent deploys. The traces establish the symptom, not the underlying cause.
2. Trace r5 separately through gateway and upstream logs. Investigate validation for the 422.
3. Reconcile order and payment state before any retry. Reuse an idempotency key if the API supports it.
4. Verify recovery with 5xx rates, tail latency and duplicate-order checks.

**Customer update** — Some checkout requests timed out. We’re checking which orders completed and will confirm their status before recommending a retry.

Assumes one service record per request ID. For distributed traces, group all spans per request.
