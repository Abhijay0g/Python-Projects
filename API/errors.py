import requests

response = requests.get(
    "https://api.agify.io/ASD"
)
print("Status Code:", response.status_code)
print("response", response.text)