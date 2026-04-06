import sys
from core.analytics import load_log_to_df, decode_basic_signals


def summarize(df, name):
    summary = {
        "name": name,
        "avg_speed": round(df["vehicle_speed_kmh"].dropna().mean(), 2),
        "max_speed": round(df["vehicle_speed_kmh"].dropna().max(), 2),
        "avg_rpm": round(df["engine_rpm"].dropna().mean(), 2),
        "max_rpm": round(df["engine_rpm"].dropna().max(), 2),
        "avg_abs_steering": round(df["steering_angle_deg"].dropna().abs().mean(), 2),
        "brake_events": int(df["brake_event"].fillna(0).sum()),
        "avg_throttle": round(df["throttle_pct"].dropna().mean(), 2),
    }
    return summary


def main(outbound_file, return_file):
    out_df = decode_basic_signals(load_log_to_df(outbound_file))
    ret_df = decode_basic_signals(load_log_to_df(return_file))

    out_summary = summarize(out_df, "outbound")
    ret_summary = summarize(ret_df, "return")

    print("=== COMPARACIÓN IDA VS VUELTA ===\n")
    for key in out_summary.keys():
        print(f"{key}: ida={out_summary[key]} | vuelta={ret_summary[key]}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python apps/compare_outbound_return.py OUTBOUND.jsonl RETURN.jsonl")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])