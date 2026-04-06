from core.analytics import load_log_to_df, summarize_ids


def compare_session_summaries(file_a, file_b):
    df_a = load_log_to_df(file_a)
    df_b = load_log_to_df(file_b)

    a = summarize_ids(df_a).rename(columns={
        "count": "count_a",
        "unique_payloads": "unique_payloads_a",
        "avg_dlc": "avg_dlc_a",
        "variability_score": "variability_score_a",
    })

    b = summarize_ids(df_b).rename(columns={
        "count": "count_b",
        "unique_payloads": "unique_payloads_b",
        "avg_dlc": "avg_dlc_b",
        "variability_score": "variability_score_b",
    })

    merged = a.merge(b, on="arbitration_id_hex", how="outer").fillna(0)
    merged["count_delta"] = merged["count_b"] - merged["count_a"]
    merged["variability_delta"] = merged["variability_score_b"] - merged["variability_score_a"]

    return merged.sort_values("count_delta", ascending=False)
