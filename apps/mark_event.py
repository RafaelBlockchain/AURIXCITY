import sys
from pathlib import Path
from core.event_marker import EventMarker


def main(session_dir, event_type, note="", severity="info"):
    events_file = Path(session_dir) / "events.jsonl"
    marker = EventMarker(events_file)
    entry = marker.mark(event_type=event_type, note=note, severity=severity)
    print(entry)


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python apps/mark_event.py SESSION_DIR EVENT_TYPE [NOTE] [SEVERITY]")
        sys.exit(1)

    session_dir = sys.argv[1]
    event_type = sys.argv[2]
    note = sys.argv[3] if len(sys.argv) > 3 else ""
    severity = sys.argv[4] if len(sys.argv) > 4 else "info"

    main(session_dir, event_type, note, severity)
