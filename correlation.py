from datetime import timedelta, timezone

WINDOW_SECONDS = 600

def correlate(event, rows, window_seconds=WINDOW_SECONDS):
    cutoff = event["timestamp"] - timedelta(seconds=window_seconds)
    scoped = [r for r in rows if r["timestamp"] >= cutoff]
    ids = [int(r["id"]) for r in scoped]
    kinds = sorted({r["event_type"] for r in scoped})
    failures = sum(1 for r in scoped if r["event_type"] == "authentication_failure")
    if failures >= 3:
        return {
            "score": min(100, 35 + failures * 15),
            "title": "Repeated authentication failures",
            "explanation": f"{failures} authentication failures for {event['principal']} on {event['asset']} within {window_seconds} seconds. Evidence event IDs: {ids}.",
            "ids": ids,
        }
    if len(kinds) >= 2 and len(scoped) >= 2:
        return {
            "score": min(100, 25 + len(kinds) * 15),
            "title": "Multiple event types correlated",
            "explanation": f"Observed {len(kinds)} event types ({', '.join(kinds)}) for the same asset and principal within {window_seconds} seconds. Evidence event IDs: {ids}.",
            "ids": ids,
        }
    return None
