from fastapi import APIRouter, HTTPException
from calculator_service.app.schemas import CalculatorRequest
from calculator_service.app.operations import calculate

router = APIRouter(prefix='/calculator')

@router.post('/calculate')
def calculate_endpoint(request: CalculatorRequest):
    try:
        result = calculate(request)
        return {'result': result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))