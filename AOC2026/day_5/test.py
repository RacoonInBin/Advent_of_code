def multiply(multiplicand: int, multiplier: int) -> int:
    x = multiplicand * multiplier
    if len(str(x)) > 4:
        return multiplicand
    else:
        return x

print(multiply(8192, 2))