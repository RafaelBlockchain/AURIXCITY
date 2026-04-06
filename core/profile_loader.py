import json
from pathlib import Path


class VehicleProfileLoader:
    def __init__(self, vehicles_dir="vehicles"):
        self.vehicles_dir = Path(vehicles_dir)

    def load(self, profile_name):
        base = self.vehicles_dir / profile_name
        if not base.exists():
            raise FileNotFoundError(f"Perfil no encontrado: {profile_name}")

        vehicle_meta = self._load_json(base / "vehicle.json")
        signals = self._load_json(base / "signals.json")

        return {
            "profile_name": profile_name,
            "vehicle": vehicle_meta,
            "signals": signals,
        }

    def _load_json(self, path):
        if not path.exists():
            return {}
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
