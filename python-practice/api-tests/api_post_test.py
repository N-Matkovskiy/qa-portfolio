import requests

url = "https://jsonplaceholder.typicode.com/posts"

payload = {
    "title": "QA test",
    "body": "Learning Python",
    "userId": 1
}

response = requests.post(url, json=payload, timeout=10)

expected = 201
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

data = response.json()

assert data["title"] == payload["title"]
assert data["body"] == payload["body"]
assert data["userId"] == payload["userId"]
assert isinstance(data["id"], int)
assert data["id"] > 0

print("POST test passed!")