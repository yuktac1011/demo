from fastapi import FastAPI
from pydantic import BaseModel
from calculator_service.app.endpoints import calculator_router

app = FastAPI()

app.include_router(calculator_router)