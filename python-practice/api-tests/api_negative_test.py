import requests

url = "https://jsonplaceholder.typicode.com/posts/101"

response = requests.get(url, timeout=10)

expected = 404
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

data = response.json()

assert isinstance(data, dict)
assert data == {}

print("Negative test passed")
