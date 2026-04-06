PROBES = {
    "static_day0": [
        "Vehículo completamente apagado. Presiona ENTER para iniciar captura.",
        "Pon contacto ON (sin arrancar). Espera 10 segundos y presiona ENTER.",
        "Arranca motor. Espera 10 segundos y presiona ENTER.",
        "Pisa freno suavemente y suelta. Presiona ENTER.",
        "Gira volante levemente izquierda y centro. Presiona ENTER.",
        "Gira volante levemente derecha y centro. Presiona ENTER.",
    ],
    "parking_lot_basic": [
        "Motor encendido, vehículo quieto. Presiona ENTER.",
        "Pisa freno y suelta. Presiona ENTER.",
        "Acelera muy suavemente (sin mover si es seguro). Presiona ENTER.",
        "Gira volante izquierda / derecha. Presiona ENTER.",
    ],
}


def get_probe_steps(probe_name="static_day0"):
    return PROBES.get(probe_name, [])
