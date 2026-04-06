import json
from datetime import datetime, timezone
from pathlib import Path


class EventMarker:
    def __init__(self, events_file):
        self.events_file = Path(events_file)
        self.events_file.parent.mkdir(parents=True, exist_ok=True)

    def mark(self, event_type, note="", severity="info", extra=None):
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "event_type": event_type,
            "severity": severity,
            "note": note,
        }

        if extra:
            entry.update(extra)

        with open(self.events_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

        return entry
