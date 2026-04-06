try:
    import can
except ImportError:
    can = None


class CANReader:
    def __init__(self, channel="can0", bustype="socketcan"):
        if can is None:
            raise ImportError("python-can no está instalado. Ejecuta: pip install python-can")

        self.bus = can.interface.Bus(channel=channel, bustype=bustype)

    def read(self, timeout=1.0):
        return self.bus.recv(timeout=timeout)
