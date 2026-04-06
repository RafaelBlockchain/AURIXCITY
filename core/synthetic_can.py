import random
from datetime import datetime


def now():
    return datetime.utcnow().isoformat()


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def encode_speed(speed_kmh: float):
    raw = int(speed_kmh * 100)
    return [raw & 0xFF, (raw >> 8) & 0xFF, 0, 0, 0, 0, 0, 0]


def encode_rpm(rpm: float):
    raw = int(rpm / 0.25)
    return [0, 0, raw & 0xFF, (raw >> 8) & 0xFF, 0, 0, 0, 0]


def encode_steering(angle_deg: float):
    raw = int(angle_deg + 1000)
    return [raw & 0xFF, (raw >> 8) & 0xFF, 0, 0, 0, 0, 0, 0]


def encode_state(brake_pressed: int, throttle_pct: int, gear: int, turn_signal: int = 0):
    return [brake_pressed, throttle_pct, gear, turn_signal, 0, 0, 0, 0]


def make_msg(arbitration_id, data, label=None):
    return {
        "timestamp_utc": now(),
        "arbitration_id": arbitration_id,
        "arbitration_id_hex": hex(arbitration_id),
        "is_extended_id": False,
        "dlc": len(data),
        "data": data,
        "label": label or {}
    }


def generate_segment_frames(segment, hz=10):
    frames = []
    steps = segment.duration_s * hz

    speed = random.uniform(segment.speed_min, max(segment.speed_min + 5, segment.speed_max))
    rpm = random.uniform(800, 1800)
    steering = 0.0

    for _ in range(steps):
        speed_delta = random.uniform(-3, 3) + (segment.throttle_max - segment.throttle_min) * 0.01
        speed = clamp(speed + speed_delta, segment.speed_min, segment.speed_max)

        throttle = random.randint(segment.throttle_min, segment.throttle_max)
        brake_pressed = 1 if random.random() < segment.brake_probability else 0

        if brake_pressed:
            throttle = 0
            speed = clamp(speed - random.uniform(2, 8), 0, segment.speed_max)

        steering += random.uniform(-segment.steering_variability, segment.steering_variability) * 0.08
        steering = clamp(steering, -450, 450)

        rpm = clamp(
            700 + speed * 35 + abs(segment.slope_pct) * 80 + throttle * 8 + random.uniform(-120, 120),
            700,
            4200
        )

        gear = 3  # simbólico: D
        turn_signal = 0

        label = {
            "road_segment": segment.name,
            "slope_pct": segment.slope_pct,
            "curvature_level": segment.curvature_level,
            "traffic_density": segment.traffic_density,
            "brake_event": brake_pressed,
        }

        frames.extend([
            make_msg(0x1A0, encode_speed(speed), label),
            make_msg(0x0C5, encode_rpm(rpm), label),
            make_msg(0x221, encode_steering(steering), label),
            make_msg(0x310, encode_state(brake_pressed, throttle, gear, turn_signal), label),
        ])

    return frames