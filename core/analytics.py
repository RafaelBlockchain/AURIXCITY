import json
import pandas as pd


def load_log_to_df(log_file):
    rows = []
    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            rows.append(json.loads(line))
    return pd.DataFrame(rows)


def summarize_ids(df):
    if df.empty:
        return pd.DataFrame()

    df = df.copy()
    df["data_hex"] = df["data"].apply(lambda x: " ".join(f"{b:02X}" for b in x))

    summary = (
        df.groupby("arbitration_id_hex")
        .agg(
            count=("arbitration_id_hex", "count"),
            unique_payloads=("data_hex", "nunique"),
            avg_dlc=("dlc", "mean"),
        )
        .reset_index()
    )
    summary["variability_score"] = (summary["unique_payloads"] / summary["count"]).round(4)
    return summary.sort_values("count", ascending=False)


def byte_variability(df):
    rows = []
    for can_id, g in df.groupby("arbitration_id_hex"):
        max_len = max(len(x) for x in g["data"])
        for i in range(max_len):
            values = []
            for arr in g["data"]:
                if i < len(arr):
                    values.append(arr[i])

            if not values:
                continue

            rows.append({
                "arbitration_id_hex": can_id,
                "byte_index": i,
                "unique_values": len(set(values)),
                "min_value": min(values),
                "max_value": max(values),
                "range_value": max(values) - min(values),
            })

    return pd.DataFrame(rows)
