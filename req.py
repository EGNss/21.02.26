import requests

def get_cars(color:str):
    url = f"http://127.0.0.1:8000/cars/{color}"
    response = requests.get(url, params={'color': color})
    return response.json()


cars = get_cars(color = 'black')
for i in cars:
    print(i)