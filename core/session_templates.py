SESSION_TEMPLATES = {
    "day0_static": {
        "description": "Primer contacto en parqueo (OFF / ON / ENGINE)",
        "route_name": "day0_static",
        "direction": "static",
        "expected_duration_min": 10,
        "steps": [
            "Vehículo apagado (OFF)",
            "Contacto ON (sin arrancar)",
            "Motor encendido",
            "Prueba de freno",
            "Prueba de volante",
        ],
    },
    "week_route_outbound": {
        "description": "Ruta ida",
        "route_name": "normandia_la_calera",
        "direction": "outbound",
        "expected_duration_min": 30,
    },
    "week_route_return": {
        "description": "Ruta regreso",
        "route_name": "normandia_la_calera",
        "direction": "return",
        "expected_duration_min": 30,
    },
    "parking_probe": {
        "description": "Pruebas en parqueo (señales)",
        "route_name": "parking_probe",
        "direction": "static",
        "expected_duration_min": 15,
    }
}


def get_template(name):
    return SESSION_TEMPLATES.get(name)


def list_templates():
    return list(SESSION_TEMPLATES.keys())
