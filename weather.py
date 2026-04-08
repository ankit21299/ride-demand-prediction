import requests

def get_weather():
    url = "https://api.open-meteo.com/v1/forecast?latitude=28.61&longitude=77.23&current_weather=true"
    res = requests.get(url).json()
    return res['current_weather']
