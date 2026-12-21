import requests
import json

url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)

print("Status code:", response.status_code)

data = response.json()
print(data)

with open("todo.json", "w") as file:
    json.dump(data, file, indent=2)

print("Saved to todo.json")