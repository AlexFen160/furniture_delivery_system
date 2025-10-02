from fastapi import APIRouter

# Относительные импорты
from ...utils.delivery_calculator import DeliveryCalculator
from ...schemas.delivery import DeliveryCalculationRequest, DeliveryCalculationResponse

router = APIRouter()

@router.post("/calculate", response_model=DeliveryCalculationResponse)
def calculate_delivery_cost(request: DeliveryCalculationRequest):
    calculator = DeliveryCalculator()
    result = calculator.calculate_delivery_cost(
        distance=10.0,
        weight=request.total_weight,
        floor=request.floor,
        has_elevator=request.has_elevator
    )
    return result