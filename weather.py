import requests
url ="https://api.open-meteo.com/v1/forecast"

params = {
    "latitude": 6.9271,
    "longitude": 79.8612,
    "current": "temperature_2m",
    "timezone": "Asia/Colombo"
}

response = requests.get(url, params=params)

print("Status code:", response.status_code)

data = response.json()
print(response.text)