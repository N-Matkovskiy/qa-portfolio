import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url, timeout=10)

expected = 200
actual = response.status_code

assert actual == expected, f"Expected {expected}, but got {actual}"

print("Test passed!")

data = response.json()


assert data["name"] == "Leanne Graham"
assert data["id"] == 1
assert data["email"] == "Sincere@april.biz"
assert data["username"] == "Bret"
assert data["address"]["city"] == "Gwenborough"


print("All tests passed!")