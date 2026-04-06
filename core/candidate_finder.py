import pandas as pd


class CandidateSignalFinder:
    def __init__(self, min_unique_values=10, min_range=5):
        self.min_unique_values = min_unique_values
        self.min_range = min_range

    def rank_candidates(self, byte_variability_df: pd.DataFrame):
        if byte_variability_df.empty:
            return pd.DataFrame()

        df = byte_variability_df.copy()

        df["candidate_score"] = (
            df["unique_values"] * 0.6 +
            df["range_value"] * 0.4
        ).round(2)

        df = df[
            (df["unique_values"] >= self.min_unique_values) &
            (df["range_value"] >= self.min_range)
        ]

        return df.sort_values("candidate_score", ascending=False)
