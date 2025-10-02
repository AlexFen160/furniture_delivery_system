from typing import Dict, Any


class DeliveryCalculator:
    def __init__(self):
        self.base_cost_per_km = 50
        self.weight_multiplier = 10
        self.floor_cost = 200

    def calculate_delivery_cost(self,
                                distance: float,
                                weight: float,
                                floor: int = 1,
                                has_elevator: bool = True) -> Dict[str, Any]:
        distance_cost = distance * self.base_cost_per_km
        weight_cost = weight * self.weight_multiplier

        if has_elevator:
            floor_cost = 0
        else:
            floor_cost = (floor - 1) * self.floor_cost if floor > 1 else 0

        total_cost = distance_cost + weight_cost + floor_cost

        return {
            "distance_cost": distance_cost,
            "weight_cost": weight_cost,
            "floor_cost": floor_cost,
            "total_cost": total_cost,
            "estimated_time": self._calculate_estimated_time(distance)
        }

    def _calculate_estimated_time(self, distance: float) -> str:
        base_time_hours = distance / 60
        preparation_time = 1
        total_hours = preparation_time + base_time_hours
        return f"{total_hours:.1f} часов"