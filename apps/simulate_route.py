import json
import sys
from pathlib import Path

from core.route_model import build_normandia_to_la_calera
from core.synthetic_can import generate_segment_frames
from core.route_waypoints import build_waypoints
from core.route_positioning import assign_waypoints_to_frames


def main(direction="outbound"):
    out_dir = Path("data/synthetic_routes")
    out_dir.mkdir(parents=True, exist_ok=True)

    out_file = out_dir / f"normandia_la_calera_{direction}.jsonl"

    segments = build_normandia_to_la_calera(direction)
    all_frames = []

    for segment in segments:
        frames = generate_segment_frames(segment, hz=10)
        all_frames.extend(frames)

    waypoints = build_waypoints(direction)
    all_frames = assign_waypoints_to_frames(all_frames, waypoints, total_km=29.0)

    with open(out_file, "w", encoding="utf-8") as f:
        for frame in all_frames:
            f.write(json.dumps(frame) + "\n")

    print(f"Ruta simulada guardada en: {out_file}")
    print(f"Frames generados: {len(all_frames)}")

if __name__ == "__main__":
    direction = sys.argv[1] if len(sys.argv) > 1 else "outbound"
    if direction not in ["outbound", "return"]:
        raise ValueError("Usa: outbound o return")
    main(direction)