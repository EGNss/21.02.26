from fastapi import FastAPI
from utils import json_to_list_dict
import os #модуль для работы с опер. системой файлами и тд.
from typing import Optional

# получаем путь к директории текущего скрипта
script_dir = os.path.dirname(os.path.abspath(__file__))
# получаем путь к JSON файлу
path_to_json = os.path.join(script_dir, 'cars.json')


# объект приложения
app = FastAPI()

# параметры запроса
@app.get("/cars")
def get_all_cars(cars_id: Optional[int]= None): # фастапи тут ждет целое число, но и разрешили не передавать этот параметр вообще
    all_cars = json_to_list_dict(path_to_json)
    if cars_id is None:
        return all_cars
    else:
        return_list = []
        for car in all_cars:
            if car["cars_id"] == cars_id:
                return_list.append(car)
        return return_list
    

@app.get("/cars/{color}")
def get_cars_color(color: str, name: Optional[str] = None):
    cars = json_to_list_dict(path_to_json)
    filtered_cars = []
    for car in cars:
        if car["color"] == color:
            filtered_cars.append(car)

    if name:
        filtered_cars = [car for car in filtered_cars if car["name"].lower() == name.lower()]
    return filtered_cars
    

@app.get("/cars/number/{number}")
def get_cars_number(number: str):
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["number"] == number:
            return_cars.append(car)
    return return_cars

@app.get("/cars/engine/volume")
def get_cars_engine():
    cars = json_to_list_dict(path_to_json)
    return_cars = []
    for car in cars:
        if car["engine"] > 2.0:
            return_cars.append(car)
    return return_cars

print("HGello")