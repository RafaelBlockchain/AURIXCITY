from typing import List, Dict


def assign_waypoints_to_frames(frames: List[Dict], waypoints: List, total_km: float = 29.0):
    """
    Asigna waypoint lógico a cada frame en función de su progreso relativo en la ruta.
    """
    total_frames = len(frames)

    for i, frame in enumerate(frames):
        progress = i / max(1, total_frames - 1)
        current_km = progress * total_km

        current_wp = waypoints[0]
        for wp in waypoints:
            if current_km >= wp.km_marker:
                current_wp = wp
            else:
                break

        frame["route_context"] = {
            "progress_pct": round(progress * 100, 2),
            "estimated_km": round(current_km, 2),
            "waypoint_name": current_wp.name,
            "zone_type": current_wp.zone_type,
            "expected_events": current_wp.expected_events,
            "expected_speed_min": current_wp.expected_speed_min,
            "expected_speed_max": current_wp.expected_speed_max,
        }

    return frames