import argparse
import time
from pathlib import Path
from datetime import datetime

from core.can_reader import CANReader
from core.heartbeat import CANHeartbeat
from core.robust_logger import RobustCANLogger
from core.rotating_writer import RotatingJSONLWriter
from core.session_manifest import SessionManifest
from core.profile_loader import VehicleProfileLoader
from core.config import (
    DEFAULT_CAN_CHANNEL,
    DEFAULT_BUSTYPE,
    DEFAULT_FLUSH_INTERVAL_S,
    DEFAULT_HEARTBEAT_TIMEOUT_S,
    DEFAULT_ROTATION_MAX_LINES,
    DEFAULT_SESSIONS_DIR,
)


def prompt(msg, default=""):
    v = input(f"{msg} [{default}]: ").strip()
    return v or default


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--vehicle", default="generic")
    parser.add_argument("--channel", default=DEFAULT_CAN_CHANNEL)
    parser.add_argument("--bustype", default=DEFAULT_BUSTYPE)
    args = parser.parse_args()

    profile = VehicleProfileLoader().load(args.vehicle)

    print("=== VEHICLE LOGGER ===")
    print(f"Perfil: {args.vehicle}")
    print(f"Vehículo: {profile['vehicle'].get('brand', '?')} {profile['vehicle'].get('model', '?')}")

    route_name = prompt("Ruta", "day0_static")
    direction = prompt("Dirección (outbound/return/static)", "static")
    weather = prompt("Clima (dry/rain/fog)", "dry")
    traffic = prompt("Tráfico (low/medium/high)", "low")
    notes = prompt("Notas", "")

    session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_dir = Path(DEFAULT_SESSIONS_DIR) / args.vehicle / session_id
    logs_dir = session_dir / "logs"
    events_file = session_dir / "events.jsonl"
    logs_dir.mkdir(parents=True, exist_ok=True)

    manifest = SessionManifest(session_dir)
    manifest.create({
        "session_id": session_id,
        "vehicle_profile": args.vehicle,
        "vehicle_meta": profile["vehicle"],
        "route_name": route_name,
        "direction": direction,
        "weather": weather,
        "traffic": traffic,
        "notes": notes,
        "events_file": str(events_file),
        "logs_dir": str(logs_dir),
        "channel": args.channel,
        "bustype": args.bustype,
        "mode": "real_read_only",
    })

    writer = RotatingJSONLWriter(logs_dir, session_id, prefix="can", max_lines=DEFAULT_ROTATION_MAX_LINES)
    logger = RobustCANLogger(writer, flush_interval_s=DEFAULT_FLUSH_INTERVAL_S)
    reader = CANReader(channel=args.channel, bustype=args.bustype)
    heartbeat = CANHeartbeat(timeout_s=DEFAULT_HEARTBEAT_TIMEOUT_S)

    msg_count = 0
    start_time = time.time()
    last_report = time.time()

    print("\nCaptura iniciada. Ctrl+C para detener.\n")

    try:
        while True:
            msg = reader.read(timeout=1.0)

            if msg:
                logger.log(msg, extra={
                    "vehicle_profile": args.vehicle,
                    "mode": "real_read_only",
                })
                heartbeat.beat()
                msg_count += 1

            now = time.time()
            if now - last_report >= 5.0:
                elapsed = now - start_time
                rate = msg_count / elapsed if elapsed > 0 else 0
                stale = heartbeat.is_stale()

                print(
                    f"[STATUS] frames={msg_count} "
                    f"rate={rate:.1f} fps "
                    f"stale={stale} "
                    f"log_file={writer.current_path.name}"
                )

                manifest.update({
                    "last_status_at": datetime.now().isoformat(),
                    "frames_logged": msg_count,
                    "avg_rate_fps": round(rate, 2),
                    "active_log_file": str(writer.current_path),
                    "can_stale": stale,
                })
                last_report = now

    except KeyboardInterrupt:
        pass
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

        print("\n=== SESIÓN FINALIZADA ===")
        print(f"Frames: {msg_count}")
        print(f"Duración: {elapsed:.1f}s")
        print(f"Sesión: {session_dir}")


if __name__ == "__main__":
    main()
