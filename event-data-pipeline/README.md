# Why did three purchase messages produce one conversion?

Run `python pipeline.py` here with Python 3.10+. The fixture uses synthetic JSON Lines and integer event times. SQLite runs in memory.

The export contains three purchase rows, including one retry. Session A converts even though its click arrives late. B has a purchase before its search. C reuses a search ID for a click, so the first payload wins. Line 10 fails schema validation.

Expected funnel **3 searches → 2 clicks → 1 purchase** by distinct session. Inspect [the query](funnel.sql) and [input](events.jsonl). To reproduce a timestamp correction, change B’s purchase tick from 2 to 6 and rerun. Two sessions should now convert.

For a real integration, investigate clock skew and ID generation before replaying data. The demo assumes unique IDs and strictly increasing event times per journey.
