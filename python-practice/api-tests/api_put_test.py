import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

payload = {
    "id": 1,
    "title": "Updated title",
    "body": "Updated text",
    "userId": 1
}

response = requests.put(url, json=payload, timeout=10)

expected = 200
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

data = response.json()

assert data["id"] == payload["id"]
assert data["title"] == payload["title"]
assert data["body"] == payload["body"]
assert data["userId"] == payload["userId"]

print("PUT test passed!")
