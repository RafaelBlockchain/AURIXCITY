import json
import sys
from pathlib import Path


def main(session_dir):
    session_dir = Path(session_dir)
    manifest_path = session_dir / "manifest.json"
    logs_dir = session_dir / "logs"
    events_file = session_dir / "events.jsonl"

    issues = []

    if not manifest_path.exists():
        issues.append("Falta manifest.json")

    log_files = sorted(logs_dir.glob("*.jsonl")) if logs_dir.exists() else []
    if not log_files:
        issues.append("No hay archivos de log")

    total_lines = 0
    for lf in log_files:
        with open(lf, "r", encoding="utf-8") as f:
            total_lines += sum(1 for _ in f)

    if total_lines == 0:
        issues.append("Los archivos de log están vacíos")

    manifest = {}
    if manifest_path.exists():
        with open(manifest_path, "r", encoding="utf-8") as f:
            manifest = json.load(f)

    print("=== VALIDACIÓN DE SESIÓN ===")
    print(f"Sesión: {session_dir}")
    print(f"Logs: {len(log_files)} archivo(s)")
    print(f"Frames totales: {total_lines}")
    print(f"Eventos: {'sí' if events_file.exists() else 'no'}")
    print(f"Estado manifest: {manifest.get('status', 'desconocido')}")

    if issues:
        print("\n⚠️ Problemas detectados:")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("\n✅ Sesión válida")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/validate_session.py SESSION_DIR")
        sys.exit(1)

    main(sys.argv[1])
