from pydantic import BaseModel

class CalculatorRequest(BaseModel):
    num1: float
    num2: float
    operation: str