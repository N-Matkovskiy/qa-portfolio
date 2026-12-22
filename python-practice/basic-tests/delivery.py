def calculate_total(price):
    if price >= 1500:
        return price
    else:
        return price + 100

expected = 1500
actual = calculate_total(1500)

assert actual == expected, f"Expected {expected}, but got {actual}"

expected = 1599
actual = calculate_total(1499)

assert actual == expected, f"Expected {expected}, but got {actual}"

expected = 1501
actual = calculate_total(1501)

assert actual == expected, f"Expected {expected}, but got {actual}"


print("All tests passed!")