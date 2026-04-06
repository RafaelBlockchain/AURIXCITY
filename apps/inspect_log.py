import sys
from core.analytics import load_log_to_df, summarize_ids, byte_variability


def main(log_file):
    df = load_log_to_df(log_file)

    print("=== RESUMEN IDs ===")
    print(summarize_ids(df).head(50).to_string(index=False))

    print("\n=== VARIABILIDAD POR BYTE ===")
    bv = byte_variability(df)
    if not bv.empty:
        print(bv.sort_values(["unique_values", "range_value"], ascending=False).head(50).to_string(index=False))
    else:
        print("Sin datos.")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/inspect_log.py LOG.jsonl")
        sys.exit(1)

    main(sys.argv[1])
