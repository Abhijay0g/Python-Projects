import requests

params = {
    "name": "Aahuti",
    "age": 12
}

response = requests.get(
    "https://api.agify.io",
    params=params
)

print(response.json())