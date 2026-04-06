class VehicleStateBuilder:
    PRIORITY_FIELDS = [
        "vehicle_speed_kmh",
        "engine_rpm",
        "steering_angle_deg",
        "brake_pressed",
        "throttle_pct",
        "gear",
    ]

    def __init__(self):
        self.state = {}

    def update_from_decoded(self, decoded_signals):
        for key, value in decoded_signals.items():
            if key.endswith("__status"):
                continue
            if value is not None:
                self.state[key] = value

    def snapshot(self):
        return {k: self.state.get(k) for k in self.PRIORITY_FIELDS}
