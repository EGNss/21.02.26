from enum import Enum
from pydantic import BaseModel,EmailStr,Field,field_validator,ValidationError
from datetime import date, datetime
from typing import Optional
import re


class Car(BaseModel):
    cars_id: int
    name: str = Field(default=..., description="Марка автомобиля", min_length=2, max_length=20)
    model: str = Field(default=..., description="Модель автомобиля", min_length=2, max_length=20)
    color: str = Field(default=..., description="Цвет автомобиля", min_length=2, max_length=20)
    engine: float = Field(default=..., ge=1.0, le=5.5, description="Объем двигателя")
    number: str = Field(default=..., description="Регистрационный знак")

    @field_validator('number')
    def validate_number_car(cls, values:str) -> str:
        if not re.match(r'^[АВЕКМНОРСТУХ]\d{3}[АВЕКМНОРСТУХ]{2}\d{2,3}$', values):
            raise ValueError("Государственный рег. знак должен иметь такой вид: 'А111АА777'")
        return values
    

def test_model(data: dict):
    try:
        cars = Car(**data)
        print(cars)
    except ValidationError as e:
        print(f"Ошибка валидации {e}")


data = {
        "cars_id": 1,
        "name": "BMW",
        "model": "F30",
        "color": "black",
        "engine": 4.4,
        "number": "А666АА124"
    }

test_model(data)