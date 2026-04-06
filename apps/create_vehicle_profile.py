import argparse
from core.profile_scaffold import VehicleProfileScaffold


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", required=True, help="Nombre interno del perfil, ej: nissan_frontier")
    parser.add_argument("--brand", required=True, help="Marca, ej: Nissan")
    parser.add_argument("--model", required=True, help="Modelo, ej: Frontier")
    parser.add_argument("--year_range", default="unknown", help="Ej: 2022+")
    parser.add_argument("--platform", default="generic", help="Ej: pickup_midsize")
    parser.add_argument("--notes", default="", help="Notas opcionales")
    args = parser.parse_args()

    scaffold = VehicleProfileScaffold()
    out_dir = scaffold.create(
        profile_name=args.profile,
        brand=args.brand,
        model=args.model,
        year_range=args.year_range,
        platform=args.platform,
        notes=args.notes,
    )

    print("=== PERFIL CREADO ===")
    print(f"Ruta: {out_dir}")


if __name__ == "__main__":
    main()
