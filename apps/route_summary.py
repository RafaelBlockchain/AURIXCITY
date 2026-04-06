import sys
from core.analytics import load_log_to_df, decode_basic_signals, summarize_by_segment


def main(log_file):
    df = load_log_to_df(log_file)
    decoded_df = decode_basic_signals(df)
    summary = summarize_by_segment(decoded_df)

    print("=== RESUMEN DE RUTA ===")
    print(summary.to_string(index=False))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/route_summary.py data/synthetic_routes/archivo.jsonl")
        sys.exit(1)

    main(sys.argv[1])