import json
from datetime import datetime

class CANLogger:
    def __init__(self, filepath):
        self.filepath = filepath

    def log(self, msg):
        entry = {
            "timestamp_utc": datetime.utcnow().isoformat(),
            "arbitration_id": msg.arbitration_id,
            "arbitration_id_hex": hex(msg.arbitration_id),
            "is_extended_id": msg.is_extended_id,
            "dlc": msg.dlc,
            "data": list(msg.data)
        }
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")