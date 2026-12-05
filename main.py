import os
from datetime import datetime, timedelta, timezone
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import EventIn
from . import store
from .correlation import correlate

app = FastAPI(title="PHANTOM Defensive Event API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

@app.on_event("startup")
def startup():
    store.initialise()

@app.get("/health")
def health():
    return {"status": "ok", "service": "phantom-api", "version": "0.1.0"}

@app.post("/events", status_code=201)
def ingest(event: EventIn):
    try:
        saved = store.insert_event(event)
        window = int(os.getenv("CORRELATION_WINDOW_SECONDS", "600"))
        rows = store.recent_events(event.asset, event.principal,
                                   event.timestamp - timedelta(seconds=window))
        candidate = correlate(saved, rows, window)
        alert = None
        if candidate:
            alert = store.insert_alert(event.asset, event.principal,
                candidate["score"], candidate["title"],
                candidate["explanation"], candidate["ids"])
        return {"event": saved, "alert": alert}
    except Exception as exc:
        raise HTTPException(status_code=503, detail="Storage or correlation unavailable") from exc

@app.get("/events")
def events(limit: int = 100):
    return store.list_events(max(1, min(limit, 500)))

@app.get("/alerts")
def alerts(limit: int = 100):
    return store.list_alerts(max(1, min(limit, 500)))
