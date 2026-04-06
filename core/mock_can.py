import json
import time
from pathlib import Path


class MockCANMessage:
    def __init__(self, arbitration_id, data, is_extended_id=False):
        self.arbitration_id = arbitration_id
        self.data = bytes(data)
        self.dlc = len(data)
        self.is_extended_id = is_extended_id


class MockCANReader:
    def __init__(self, jsonl_file, loop=True, pace_hz=None):
        self.jsonl_file = Path(jsonl_file)
        self.loop = loop
        self.pace_hz = pace_hz
        self.frames = self._load_frames()
        self.index = 0

    def _load_frames(self):
        frames = []
        with open(self.jsonl_file, "r", encoding="utf-8") as f:
            for line in f:
                frames.append(json.loads(line))
        return frames

    def read(self, timeout=1.0):
        if not self.frames:
            time.sleep(timeout)
            return None

        if self.index >= len(self.frames):
            if self.loop:
                self.index = 0
            else:
                time.sleep(timeout)
                return None

        frame = self.frames[self.index]
        self.index += 1

        if self.pace_hz:
            time.sleep(1.0 / self.pace_hz)

        return MockCANMessage(
            arbitration_id=frame["arbitration_id"],
            data=frame["data"],
            is_extended_id=frame.get("is_extended_id", False),
        )
