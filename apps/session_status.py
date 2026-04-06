import json
import sys
from pathlib import Path


def main(session_dir):
    manifest_path = Path(session_dir) / "manifest.json"

    if not manifest_path.exists():
        print("No existe manifest.json en esa sesión.")
        sys.exit(1)

    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    print(json.dumps(manifest, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/session_status.py SESSION_DIR")
        sys.exit(1)

    main(sys.argv[1])
