from dataclasses import dataclass
from typing import List


@dataclass
class RouteWaypoint:
    name: str
    km_marker: float
    expected_speed_min: int
    expected_speed_max: int
    zone_type: str
    expected_events: List[str]


def build_waypoints(direction: str = "outbound") -> List[RouteWaypoint]:
    if direction == "outbound":
        return [
            RouteWaypoint("normandia_start", 0.0, 0, 35, "urban", ["stop", "start", "turn"]),
            RouteWaypoint("urban_transition", 3.0, 10, 50, "urban_connector", ["brake", "turn"]),
            RouteWaypoint("main_connection", 8.0, 30, 70, "arterial", ["accelerate"]),
            RouteWaypoint("eastern_access", 15.0, 35, 85, "corridor", ["steady_cruise"]),
            RouteWaypoint("climb_entry", 20.0, 20, 65, "incline", ["throttle_rise", "steering"]),
            RouteWaypoint("mountain_curves", 24.0, 20, 60, "curves", ["brake", "steering", "curve"]),
            RouteWaypoint("toll_approach", 28.0, 0, 25, "toll_zone", ["brake", "queue", "stop"]),
            RouteWaypoint("la_calera_turnaround", 29.0, 0, 15, "turnaround", ["turn", "stop"]),
        ]

    elif direction == "return":
        return [
            RouteWaypoint("return_departure", 0.0, 0, 20, "turnaround", ["start", "turn"]),
            RouteWaypoint("descent_curves", 4.0, 20, 70, "curves_descent", ["brake", "curve", "steering"]),
            RouteWaypoint("eastern_return", 10.0, 35, 85, "corridor", ["steady_cruise"]),
            RouteWaypoint("city_reentry", 22.0, 15, 60, "urban_connector", ["brake", "turn"]),
            RouteWaypoint("normandia_finish", 29.0, 0, 30, "urban", ["stop", "park"]),
        ]

    else:
        raise ValueError("direction debe ser 'outbound' o 'return'")