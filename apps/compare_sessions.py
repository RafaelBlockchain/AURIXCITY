import sys
from core.session_compare import compare_session_summaries


def main(file_a, file_b):
    df = compare_session_summaries(file_a, file_b)
    print(df.head(100).to_string(index=False))


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python apps/compare_sessions.py A.jsonl B.jsonl")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])
