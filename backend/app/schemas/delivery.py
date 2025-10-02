from pydantic import BaseModel

class DeliveryCalculationRequest(BaseModel):
    address: str
    total_weight: float
    floor: int = 1
    has_elevator: bool = True

class DeliveryCalculationResponse(BaseModel):
    distance_cost: float
    weight_cost: float
    floor_cost: float
    total_cost: float
    estimated_time: str