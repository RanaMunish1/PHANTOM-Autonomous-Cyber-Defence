from datetime import datetime, timezone, timedelta
from app.correlation import correlate

def test_three_auth_failures_create_explainable_candidate():
    now = datetime.now(timezone.utc)
    rows = [
        {"id": 1, "timestamp": now-timedelta(seconds=20), "event_type": "authentication_failure"},
        {"id": 2, "timestamp": now-timedelta(seconds=10), "event_type": "authentication_failure"},
        {"id": 3, "timestamp": now, "event_type": "authentication_failure"},
    ]
    result = correlate(rows[-1], rows)
    assert result is not None
    assert result["score"] == 80
    assert result["ids"] == [1, 2, 3]
    assert "3 authentication failures" in result["explanation"]

def test_single_event_does_not_alert():
    now = datetime.now(timezone.utc)
    event = {"id": 1, "timestamp": now, "event_type": "process_start"}
    assert correlate(event, [event]) is None
