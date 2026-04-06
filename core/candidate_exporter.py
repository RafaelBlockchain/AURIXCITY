import json
from pathlib import Path


class CandidateSignalExporter:
    def __init__(self, output_path):
        self.output_path = Path(output_path)
        self.output_path.parent.mkdir(parents=True, exist_ok=True)

    def export(self, ranked_df, top_n=25, default_status="candidate"):
        selections = ranked_df.head(top_n).copy()

        signals_map = {}

        for _, row in selections.iterrows():
            can_id = row["arbitration_id_hex"]
            byte_index = int(row["byte_index"])

            if can_id not in signals_map:
                signals_map[can_id] = {"signals": {}}

            signal_name = f"candidate_signal_b{byte_index}"

            # Evita colisiones
            suffix = 1
            original_name = signal_name
            while signal_name in signals_map[can_id]["signals"]:
                suffix += 1
                signal_name = f"{original_name}_{suffix}"

            signals_map[can_id]["signals"][signal_name] = {
                "status": default_status,
                "start_byte": byte_index,
                "length_bytes": 1,
                "endianness": "little",
                "signed": False,
                "scale": 1.0,
                "offset": 0,
                "notes": f"Auto-exported candidate | score={row.get('candidate_score')}"
            }

        with open(self.output_path, "w", encoding="utf-8") as f:
            json.dump(signals_map, f, indent=2, ensure_ascii=False)

        return self.output_path
