import argparse
from core.probe_workflow import get_probe_steps


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--probe", default="static_day0")
    args = parser.parse_args()

    steps = get_probe_steps(args.probe)
    if not steps:
        print("Probe no encontrado.")
        return

    print(f"=== GUIDED PROBE: {args.probe} ===\n")

    for i, step in enumerate(steps, start=1):
        input(f"[Paso {i}/{len(steps)}] {step}")

    print("\nProbe completado.")


if __name__ == "__main__":
    main()
