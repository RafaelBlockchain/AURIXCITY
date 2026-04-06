import json
from pathlib import Path


class VehicleRegistry:
    def __init__(self, vehicles_dir="vehicles"):
        self.vehicles_dir = Path(vehicles_dir)
        self.index_path = self.vehicles_dir / "index.json"
        self.easy_path = self.vehicles_dir / "easy_targets.json"
        self.hard_path = self.vehicles_dir / "hard_targets.json"
        self.routes_path = self.vehicles_dir / "route_targets.json"

    def _load_json(self, path):
        if not path.exists():
            return {}
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    def load_index(self):
        return self._load_json(self.index_path)

    def load_easy_targets(self):
        return self._load_json(self.easy_path)

    def load_hard_targets(self):
        return self._load_json(self.hard_path)

    def load_routes(self):
        return self._load_json(self.routes_path)

    def list_profiles(self):
        data = self.load_index()
        return [v["profile"] for v in data.get("vehicles", [])]

    def get_vehicle(self, profile):
        data = self.load_index()
        for v in data.get("vehicles", []):
            if v["profile"] == profile:
                return v
        return None

    def get_priority(self, profile):
        vehicle = self.get_vehicle(profile)
        if not vehicle:
            return None
        return vehicle.get("priority")

    def get_recommended_route(self, profile):
        vehicle = self.get_vehicle(profile)
        if not vehicle:
            return None
        return vehicle.get("recommended_route")

    def get_route_definition(self, route_name):
        routes = self.load_routes().get("routes", {})
        return routes.get(route_name)

    def list_by_category(self, category):
        data = self.load_index()
        return [v for v in data.get("vehicles", []) if v.get("category") == category]

    def list_by_priority(self, priority):
        data = self.load_index()
        return [v for v in data.get("vehicles", []) if v.get("priority") == priority]
