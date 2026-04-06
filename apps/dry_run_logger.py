import argparse
import time
from pathlib import Path
from datetime import datetime

from core.heartbeat import CANHeartbeat
from core.robust_logger import RobustCANLogger
from core.rotating_writer import RotatingJSONLWriter
from core.session_manifest import SessionManifest
from core.mock_can import MockCANReader
from core.profile_loader import VehicleProfileLoader
from core.config import (
    DEFAULT_SESSIONS_DIR,
    DEFAULT_FLUSH_INTERVAL_S,
    DEFAULT_HEARTBEAT_TIMEOUT_S,
)


def prompt(msg, default=""):
    v = input(f"{msg} [{default}]: ").strip()
    return v or default


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--vehicle", default="generic")
    parser.add_argument("--source", default="")
    args = parser.parse_args()

    profile = VehicleProfileLoader().load(args.vehicle)

    print("=== DRY RUN LOGGER ===")
    print(f"Perfil: {args.vehicle}")
    print(f"Vehículo: {profile['vehicle'].get('brand', '?')} {profile['vehicle'].get('model', '?')}")

    route_name = prompt("Ruta", "normandia_la_calera")
    direction = prompt("Dirección (outbound/return)", "outbound")
    weather = prompt("Clima", "dry")
    traffic = prompt("Tráfico", "medium")
    notes = prompt("Notas", "dry-run simulation")

    source_file = args.source or f"data/synthetic_routes/normandia_la_calera_{direction}.jsonl"

    session_id = datetime.now().strftime("%Y%m%d_%H%M%S") + "_dryrun"
    session_dir = Path(DEFAULT_SESSIONS_DIR) / args.vehicle / session_id
    logs_dir = session_dir / "logs"
    events_file = session_dir / "events.jsonl"
    logs_dir.mkdir(parents=True, exist_ok=True)

    manifest = SessionManifest(session_dir)
    manifest.create({
        "session_id": session_id,
        "vehicle_profile": args.vehicle,
        "vehicle_meta": profile["vehicle"],
        "mode": "dry_run",
        "route_name": route_name,
        "direction": direction,
        "weather": weather,
        "traffic": traffic,
        "notes": notes,
        "events_file": str(events_file),
        "logs_dir": str(logs_dir),
        "source_file": source_file,
    })

    writer = RotatingJSONLWriter(logs_dir, session_id, prefix="can", max_lines=20000)
    logger = RobustCANLogger(writer, flush_interval_s=DEFAULT_FLUSH_INTERVAL_S)
    reader = MockCANReader(source_file, loop=False, pace_hz=100)
    heartbeat = CANHeartbeat(timeout_s=DEFAULT_HEARTBEAT_TIMEOUT_S)

    msg_count = 0
    start_time = time.time()
    last_report = time.time()

    try:
        while True:
            msg = reader.read(timeout=1.0)

            if msg:
                logger.log(msg, extra={
                    "vehicle_profile": args.vehicle,
                    "mode": "dry_run",
                })
                heartbeat.beat()
                msg_count += 1
            else:
                break

            now = time.time()
            if now - last_report >= 5.0:
                elapsed = now - start_time
                rate = msg_count / elapsed if elapsed > 0 else 0
                stale = heartbeat.is_stale()

                print(
                    f"[DRY-RUN STATUS] frames={msg_count} "
                    f"rate={rate:.1f} fps "
                    f"stale={stale}"
                )

                manifest.update({
                    "last_status_at": datetime.now().isoformat(),
                    "frames_logged": msg_count,
                    "avg_rate_fps": round(rate, 2),
                    "active_log_file": str(writer.current_path),
                    "can_stale": stale,
                })
                last_report = now

    finally:
        elapsed = time.time() - start_time
        rate = msg_count / elapsed if elapsed > 0 else 0
        logger.close()

        manifest.update({
            "status": "completed",
            "ended_at": datetime.now().isoformat(),
            "frames_logged": msg_count,
            "duration_s": round(elapsed, 2),
            "avg_rate_fps": round(rate, 2),
        })

        print("\n=== DRY-RUN FINALIZADO ===")
        print(f"Frames: {msg_count}")
        print(f"Sesión: {session_dir}")


if __name__ == "__main__":
    main()
