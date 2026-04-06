import json
from datetime import datetime
from pathlib import Path


class SessionManifest:
    def __init__(self, session_dir):
        self.session_dir = Path(session_dir)
        self.session_dir.mkdir(parents=True, exist_ok=True)
        self.manifest_path = self.session_dir / "manifest.json"

    def create(self, payload):
        payload["created_at"] = datetime.now().isoformat()
        payload["status"] = "running"

        with open(self.manifest_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)

    def update(self, updates):
        if not self.manifest_path.exists():
            raise FileNotFoundError("manifest.json no existe")

        with open(self.manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)

        manifest.update(updates)

        with open(self.manifest_path, "w", encoding="utf-8") as f:
            json.dump(manifest, f, indent=2, ensure_ascii=False)
