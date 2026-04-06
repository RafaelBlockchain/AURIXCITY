import json
import sys
import pandas as pd

def main(log_file):
    rows = []

    with open(log_file, "r", encoding="utf-8") as f:
        for line in f:
            rows.append(json.loads(line))

    df = pd.DataFrame(rows)
    out_file = log_file.replace(".jsonl", ".csv")
    df.to_csv(out_file, index=False)

    print(f"CSV exportado a: {out_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/export_csv.py data/raw_logs/archivo.jsonl")
        sys.exit(1)

    main(sys.argv[1])export_csv