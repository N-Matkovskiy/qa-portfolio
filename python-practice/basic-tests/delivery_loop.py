def calculate_total(price):
    if price >= 1500:
        return price
    else:
        return price + 100


test_cases = [
    (1499, 1599),
    (1500, 1500),
    (1501, 1501),
    (500, 600),
    (1000, 1100),
    (2000, 2000),
    (5000, 5000)



]

for price, expected in test_cases:
    actual = calculate_total(price)

    assert actual == expected, f"Expected {expected}, but got {actual}"

    print(f"PASS: {price} -> {actual}")