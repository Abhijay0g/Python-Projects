import requests

response = requests.get("https://api.agify.io?name=Rahul")

print("Status Code:", response.status_code)
print("URL:", response.url)
print("Headers:", response.headers)
print("Text:", response.text)
print("JSON:", response.json())