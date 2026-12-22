import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.delete(url, timeout=10)

expected = 200
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

data = response.json()

assert isinstance(data, dict)
assert data == {}

print("DELETE test passed!")