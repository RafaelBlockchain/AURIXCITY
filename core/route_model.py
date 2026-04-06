from dataclasses import dataclass
from typing import List


@dataclass
class RouteSegment:
    name: str
    duration_s: int
    speed_min: int
    speed_max: int
    steering_variability: int
    brake_probability: float
    throttle_min: int
    throttle_max: int
    slope_pct: float
    curvature_level: int
    traffic_density: int


def build_normandia_to_la_calera(direction: str = "outbound") -> List[RouteSegment]:
    """
    Modelo sintético del trayecto:
    Farmatodo Normandía -> corredor oriental -> peaje Los Patios / acceso La Calera
    """

    if direction == "outbound":
        return [
            RouteSegment("normandia_urban_exit", 600, 0, 45, 25, 0.20, 0, 35, 0.0, 2, 8),
            RouteSegment("arterial_connection", 900, 20, 70, 15, 0.08, 10, 45, 1.0, 2, 6),
            RouteSegment("eastern_corridor_approach", 900, 35, 85, 18, 0.06, 15, 50, 2.0, 3, 5),
            RouteSegment("patios_climb", 1200, 20, 65, 35, 0.12, 20, 60, 5.5, 6, 4),
            RouteSegment("toll_approach", 240, 0, 25, 10, 0.30, 0, 20, 2.0, 2, 7),
        ]

    elif direction == "return":
        return [
            RouteSegment("toll_departure", 240, 0, 30, 12, 0.20, 0, 25, -1.0, 2, 6),
            RouteSegment("patios_descent", 1200, 20, 70, 38, 0.18, 0, 35, -6.0, 6, 5),
            RouteSegment("eastern_corridor_return", 900, 35, 85, 18, 0.05, 10, 45, -1.5, 3, 5),
            RouteSegment("arterial_return", 900, 15, 65, 18, 0.10, 5, 40, 0.0, 2, 7),
            RouteSegment("normandia_arrival", 600, 0, 35, 22, 0.25, 0, 30, 0.0, 2, 9),
        ]

    else:
        raise ValueError("direction debe ser 'outbound' o 'return'")