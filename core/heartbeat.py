import time


class CANHeartbeat:
    def __init__(self, timeout_s=3.0):
        self.timeout_s = timeout_s
        self.last_msg_time = None

    def beat(self):
        self.last_msg_time = time.time()

    def is_stale(self):
        if self.last_msg_time is None:
            return False
        return (time.time() - self.last_msg_time) > self.timeout_s

    def age(self):
        if self.last_msg_time is None:
            return None
        return time.time() - self.last_msg_time
