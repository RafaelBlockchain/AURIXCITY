import json
from pathlib import Path


class VehicleProfileScaffold:
    def __init__(self, vehicles_dir="vehicles"):
        self.vehicles_dir = Path(vehicles_dir)

    def create(self, profile_name, brand, model, year_range="unknown", platform="generic", notes=""):
        profile_dir = self.vehicles_dir / profile_name
        profile_dir.mkdir(parents=True, exist_ok=True)

        vehicle_json = {
            "brand": brand,
            "model": model,
            "year_range": year_range,
            "platform": platform,
            "notes": notes,
        }

        signals_json = {}

        with open(profile_dir / "vehicle.json", "w", encoding="utf-8") as f:
            json.dump(vehicle_json, f, indent=2, ensure_ascii=False)

        with open(profile_dir / "signals.json", "w", encoding="utf-8") as f:
            json.dump(signals_json, f, indent=2, ensure_ascii=False)

        return profile_dir
