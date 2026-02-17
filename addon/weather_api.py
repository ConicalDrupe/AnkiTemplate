from pprint import pprint

import requests

url = "https://api.open-meteo.com/v1/forecast"

def getCurrentTemperature(lat: float,lon: float):
    params = {
        "latitude": lat,
        "longitude": lon,
        "hourly": "temperature_2m",
        "forecast_days": 1,
    }
    
    # response is hourly forecast
    response = requests.get(url=url,params=params)

    if response.status_code == 200:
        data = response.json()
        # pprint(data)
        current_temp = data['hourly']['temperature_2m'][0]
        return current_temp
    else:
        raise requests.HTTPError("HTTP non 200 Status Code")

if __name__ == "__main__":
    num = getCurrentTemperature(33.95,34.54)
    print(f'Current Temperature is: {num} C')
