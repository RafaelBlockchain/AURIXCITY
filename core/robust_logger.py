import json
import time
from datetime import datetime, timezone


class RobustCANLogger:
    def __init__(self, writer, flush_interval_s=2.0):
        self.writer = writer
        self.flush_interval_s = flush_interval_s
        self.last_flush = time.time()
        self.total_logged = 0

    def log(self, msg, extra=None):
        entry = {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "arbitration_id": msg.arbitration_id,
            "arbitration_id_hex": hex(msg.arbitration_id),
            "is_extended_id": msg.is_extended_id,
            "dlc": msg.dlc,
            "data": list(msg.data),
        }

        if extra:
            entry.update(extra)

        self.writer.write_line(json.dumps(entry, ensure_ascii=False))
        self.total_logged += 1

        now = time.time()
        if now - self.last_flush >= self.flush_interval_s:
            self.writer.flush()
            self.last_flush = now

    def close(self):
        self.writer.flush()
        self.writer.close()
