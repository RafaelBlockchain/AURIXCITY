import json
from pathlib import Path


class SessionClassifier:
    def __init__(self):
        pass

    def classify(self, session_dir):
        session_dir = Path(session_dir)
        manifest_path = session_dir / "manifest.json"

        if not manifest_path.exists():
            return "unknown"

        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)

        route = manifest.get("route_name", "")
        direction = manifest.get("direction", "")
        duration = manifest.get("duration_s", 0)

        # reglas simples pero efectivas
        if route == "day0_static":
            return "day0"

        if "parking" in route:
            return "probe"

        if route == "normandia_la_calera":
            if direction == "outbound":
                return "route_outbound"
            if direction == "return":
                return "route_return"

        if duration < 300:
            return "short_test"

        return "unknown"
