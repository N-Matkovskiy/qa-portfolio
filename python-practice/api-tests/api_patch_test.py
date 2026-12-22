import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

payload = {
    "title": "Only title changed"
}

response = requests.patch(url, json=payload, timeout=10)

expected = 200
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

data = response.json()

assert data["id"] == 1
assert data["title"] == payload["title"]
assert data["userId"] == 1

print("PATCH test passed!")