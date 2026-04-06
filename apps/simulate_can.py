import json
import random
import time
from datetime import datetime
from pathlib import Path

OUT_FILE = Path("data/raw_logs/simulated_session.jsonl")
OUT_FILE.parent.mkdir(parents=True, exist_ok=True)

def now():
    return datetime.utcnow().isoformat()

def make_msg(arbitration_id, data):
    return {
        "timestamp_utc": now(),
        "arbitration_id": arbitration_id,
        "arbitration_id_hex": hex(arbitration_id),
        "is_extended_id": False,
        "dlc": len(data),
        "data": data
    }

def main():
    print(f"Generando tráfico CAN simulado en: {OUT_FILE}")

    speed = 0
    rpm = 800
    steering = 0

    with open(OUT_FILE, "w", encoding="utf-8") as f:
        for i in range(3000):
            # velocidad
            speed = max(0, min(120, speed + random.randint(-2, 3)))
            speed_raw = int(speed * 100)
            msg_speed = make_msg(0x1A0, [
                speed_raw & 0xFF,
                (speed_raw >> 8) & 0xFF,
                0, 0, 0, 0, 0, 0
            ])

            # rpm
            rpm = max(700, min(3500, rpm + random.randint(-80, 120)))
            rpm_raw = int(rpm / 0.25)
            msg_rpm = make_msg(0x0C5, [
                0, 0,
                rpm_raw & 0xFF,
                (rpm_raw >> 8) & 0xFF,
                0, 0, 0, 0
            ])

            # volante
            steering = max(-450, min(450, steering + random.randint(-10, 10)))
            steering_raw = steering + 1000
            msg_steer = make_msg(0x221, [
                steering_raw & 0xFF,
                (steering_raw >> 8) & 0xFF,
                0, 0, 0, 0, 0, 0
            ])

            # freno / pedal / marcha
            brake = random.choice([0, 0, 0, 1])
            throttle = random.randint(0, 100)
            gear = random.choice([0, 1, 2, 3])  # P,R,N,D simbólico
            msg_state = make_msg(0x310, [
                brake,
                throttle,
                gear,
                0, 0, 0, 0, 0
            ])

            for msg in [msg_speed, msg_rpm, msg_steer, msg_state]:
                f.write(json.dumps(msg) + "\n")

            time.sleep(0.002)

    print("Simulación completada.")

if __name__ == "__main__":
    main()