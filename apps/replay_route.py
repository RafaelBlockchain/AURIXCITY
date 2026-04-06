import json
import sys
import time

def main(log_file, speedup=20):
    print(f"=== REPLAY DE RUTA ===")
    print(f"Archivo: {log_file}")
    print(f"Speedup: x{speedup}")
    print("Ctrl+C para detener\n")

    with open(log_file, "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            entry = json.loads(line)

            can_id = entry["arbitration_id_hex"]
            data_hex = " ".join(f"{b:02X}" for b in entry["data"])
            label = entry.get("label", {})

            segment = label.get("road_segment", "unknown")
            brake = label.get("brake_event", 0)
            slope = label.get("slope_pct", 0)

            print(
                f"[{i:06d}] "
                f"ID={can_id} "
                f"DATA={data_hex} "
                f"SEG={segment} "
                f"BRAKE={brake} "
                f"SLOPE={slope}"
            )

            time.sleep(1 / speedup)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/replay_route.py data/synthetic_routes/archivo.jsonl [speedup]")
        sys.exit(1)

    log_file = sys.argv[1]
    speedup = float(sys.argv[2]) if len(sys.argv) > 2 else 20
    main(log_file, speedup)