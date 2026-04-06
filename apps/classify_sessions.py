import sys
from pathlib import Path
from core.session_classifier import SessionClassifier


def main(base_dir):
    base_dir = Path(base_dir)
    classifier = SessionClassifier()

    sessions = list(base_dir.glob("*/*"))

    for s in sessions:
        if s.is_dir():
            classification = classifier.classify(s)
            print(f"{s} → {classification}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python apps/classify_sessions.py data/sessions")
        sys.exit(1)

    main(sys.argv[1])
