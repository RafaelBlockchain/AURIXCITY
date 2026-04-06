import argparse
from core.session_templates import get_template


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", required=True)
    args = parser.parse_args()

    template = get_template(args.template)

    if not template:
        print("Plantilla no encontrada.")
        return

    print("=== INICIO DE SESIÓN ===")
    print(f"Tipo: {args.template}")
    print(f"Descripción: {template.get('description')}")
    print(f"Ruta: {template.get('route_name')}")
    print(f"Duración estimada: {template.get('expected_duration_min')} min")

    steps = template.get("steps", [])
    if steps:
        print("\nPasos sugeridos:")
        for i, step in enumerate(steps, 1):
            print(f"{i}. {step}")

    print("\n👉 Ahora ejecuta run_logger.py con estos parámetros.")
