import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1", timeout=10)

print(response.status_code)
user = response.json()

print(user["name"])
print(user["email"])         # email
print(user["address"]["city"])  # город
print(user["company"]["name"])  # название компании