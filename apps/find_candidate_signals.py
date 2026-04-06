import sys
from core.analytics import load_log_to_df, byte_variability
from core.candidate_finder import CandidateSignalFinder


def main(log_file):
    df = load_log_to_df(log_file)
    bv = byte_variability(df)
    finder = CandidateSignalFinder(min_unique_values=10, min_range=5)
    ranked = finder.rank_candidates(bv)

    if ranked.empty:
        print("No se encontraron candidatos fuertes.")
    else:
        print(ranked.head(100).to_string(index=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/find_candidate_signals.py LOG.jsonl")
        sys.exit(1)

    main(sys.argv[1])
