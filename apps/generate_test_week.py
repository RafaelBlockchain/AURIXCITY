import shutil
from pathlib import Path

from datetime import datetime


def main():
    synthetic_dir = Path("data/synthetic_routes")
    week_dir = Path("data/sessions/test_week")
    week_dir.mkdir(parents=True, exist_ok=True)

    outbound = synthetic_dir / "normandia_la_calera_outbound.jsonl"
    ret = synthetic_dir / "normandia_la_calera_return.jsonl"

    if not outbound.exists() or not ret.exists():
        raise FileNotFoundError("Primero corre simulate_route.py para outbound y return.")

    for day in range(1, 8):
        day_dir = week_dir / f"day_{day:02d}"
        day_dir.mkdir(exist_ok=True)

        shutil.copy(outbound, day_dir / f"{datetime.now().strftime('%Y%m%d')}_outbound.jsonl")
        shutil.copy(ret, day_dir / f"{datetime.now().strftime('%Y%m%d')}_return.jsonl")

    print(f"Semana sintética generada en: {week_dir}")


if __name__ == "__main__":
    main()