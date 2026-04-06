class SignalDecoder:
    def __init__(self, profile):
        self.profile = profile
        self.signals_map = profile.get("signals", {})

    def decode_frame(self, frame):
        can_id_hex = frame.get("arbitration_id_hex")
        data = frame.get("data", [])

        if can_id_hex not in self.signals_map:
            return {}

        result = {}
        signal_block = self.signals_map[can_id_hex].get("signals", {})

        for signal_name, spec in signal_block.items():
            try:
                value = self._decode_signal(data, spec)
                if spec.get("as_bool", False):
                    value = bool(value) if value is not None else None

                result[signal_name] = value
                result[f"{signal_name}__status"] = spec.get("status", "unknown")
            except Exception:
                result[signal_name] = None
                result[f"{signal_name}__status"] = "decode_error"

        return result

    def _decode_signal(self, data, spec):
        start_byte = spec["start_byte"]
        length_bytes = spec["length_bytes"]
        endianness = spec.get("endianness", "little")
        signed = spec.get("signed", False)
        scale = spec.get("scale", 1.0)
        offset = spec.get("offset", 0)

        raw_bytes = data[start_byte:start_byte + length_bytes]
        if len(raw_bytes) < length_bytes:
            return None

        raw = int.from_bytes(bytes(raw_bytes), byteorder=endianness, signed=signed)
        return raw * scale + offset
