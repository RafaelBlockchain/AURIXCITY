import sys
from pathlib import Path

from core.analytics import load_log_to_df, byte_variability
from core.candidate_finder import CandidateSignalFinder
from core.candidate_exporter import CandidateSignalExporter


def main(log_file, output_json):
    df = load_log_to_df(log_file)
    bv = byte_variability(df)

    finder = CandidateSignalFinder(min_unique_values=10, min_range=5)
    ranked = finder.rank_candidates(bv)

    if ranked.empty:
        print("No se encontraron candidatos fuertes.")
        return

    exporter = CandidateSignalExporter(output_json)
    out_path = exporter.export(ranked, top_n=25)

    print("=== EXPORTACIÓN COMPLETADA ===")
    print(f"Log fuente: {log_file}")
    print(f"Archivo exportado: {out_path}")
    print(f"Candidatos exportados: {min(25, len(ranked))}")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Uso: python apps/export_candidate_signals.py LOG.jsonl OUTPUT.json")
        sys.exit(1)

    main(sys.argv[1], sys.argv[2])
