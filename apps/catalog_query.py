import argparse
from core.vehicle_registry import VehicleRegistry


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", action="store_true", help="Lista todos los perfiles")
    parser.add_argument("--profile", help="Muestra un perfil específico")
    parser.add_argument("--priority", help="Filtra por prioridad: easy / medium / hard")
    parser.add_argument("--category", help="Filtra por categoría: pickup / suv / sedan_hatch")
    args = parser.parse_args()

    registry = VehicleRegistry()

    if args.list:
        for p in registry.list_profiles():
            print(p)
        return

    if args.profile:
        vehicle = registry.get_vehicle(args.profile)
        if not vehicle:
            print("Perfil no encontrado.")
            return
        for k, v in vehicle.items():
            print(f"{k}: {v}")
        return

    if args.priority:
        for v in registry.list_by_priority(args.priority):
            print(f"{v['profile']} | {v['brand']} {v['model']}")
        return

    if args.category:
        for v in registry.list_by_category(args.category):
            print(f"{v['profile']} | {v['brand']} {v['model']}")
        return

    print("Nada que hacer. Usa --help")


if __name__ == "__main__":
    main()
