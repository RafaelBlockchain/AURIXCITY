from core.profile_scaffold import VehicleProfileScaffold
from core.session_templates import list_templates
from core.vehicle_registry import VehicleRegistry


class OnboardingWizard:
    def __init__(self):
        self.scaffold = VehicleProfileScaffold()
        self.registry = VehicleRegistry()

    def run(self):
        print("=== AURIXCITY VEHICLE ONBOARDING ===\n")

        profiles = self.registry.list_profiles()

        print("Vehículos disponibles en catálogo:")
        for i, p in enumerate(profiles, 1):
            print(f"{i}. {p}")

        print("\nOpciones:")
        print("1) Cargar vehículo existente del catálogo")
        print("2) Crear vehículo manualmente")

        mode = input("\nSelecciona opción [1/2]: ").strip()

        if mode == "1":
            profile = input("Escribe el profile exacto: ").strip()
            vehicle = self.registry.get_vehicle(profile)

            if not vehicle:
                print("❌ Perfil no encontrado en catálogo.")
                return

            print("\n=== VEHÍCULO SELECCIONADO ===")
            print(f"Marca: {vehicle['brand']}")
            print(f"Modelo: {vehicle['model']}")
            print(f"Categoría: {vehicle['category']}")
            print(f"Electrificación: {vehicle['electrification']}")
            print(f"Dificultad: {vehicle['difficulty']}")
            print(f"Prioridad: {vehicle['priority']}")
            print(f"Ruta recomendada: {vehicle['recommended_route']}")

            route_def = self.registry.get_route_definition(vehicle["recommended_route"])
            if route_def:
                print("\n=== RUTA RECOMENDADA ===")
                print(f"Nombre: {route_def.get('name')}")
                print(f"Tipo: {route_def.get('type')}")
                print(f"Origen: {route_def.get('origin')}")
                print(f"Destino: {route_def.get('destination')}")
                print(f"Propósito: {route_def.get('purpose')}")

            path = self.scaffold.create(
                profile_name=vehicle["profile"],
                brand=vehicle["brand"],
                model=vehicle["model"],
                year_range="2026",
                platform=vehicle["category"],
                notes=f"AURIXCITY onboarding from registry | route={vehicle['recommended_route']} | difficulty={vehicle['difficulty']}"
            )

            print(f"\n✔ Perfil listo en: {path}")

        elif mode == "2":
            profile = input("Nombre del perfil (ej: toyota_hilux): ").strip()
            brand = input("Marca: ").strip()
            model = input("Modelo: ").strip()
            year = input("Año o rango (ej: 2026): ").strip()
            platform = input("Plataforma (ej: pickup_midsize): ").strip()

            path = self.scaffold.create(
                profile_name=profile,
                brand=brand,
                model=model,
                year_range=year,
                platform=platform,
                notes="Auto-generated via onboarding wizard"
            )

            print(f"\n✔ Perfil creado en: {path}")

        else:
            print("❌ Opción inválida.")
            return

        print("\n=== PLAN DE PRUEBAS RECOMENDADO ===")
        print("Día 0:")
        print("- Conectar OBD-II")
        print("- Probar bitrates (500k / 250k / 125k)")
        print("- Capturar OFF / ON / ENGINE")
        print("- Verificar riqueza del bus")

        print("\nSemana 1:")
        print("- Ruta fija ida y vuelta")
        print("- Mismas condiciones cada día")
        print("- Mínimo 5 días")

        print("\nPlantillas disponibles:")
        for t in list_templates():
            print(f"- {t}")

        print("\n✔ Onboarding completado.")
