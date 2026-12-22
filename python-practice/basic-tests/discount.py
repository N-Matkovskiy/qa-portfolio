def apply_discount(total):
    if total >= 1000:
        return total * 0.9
    else:
        return total


assert apply_discount(999) == 999

actual = apply_discount(1000)
assert actual == 900, f"Expected 900, but got {actual}"

actual = apply_discount(500)
assert actual == 500, f"Expected 500, but got {actual}"

actual = apply_discount(2000)
assert actual == 1800, f"Expected 1800, but got {actual}"

print("All tests passed!")