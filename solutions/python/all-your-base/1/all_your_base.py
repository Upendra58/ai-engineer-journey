
def rebase(input_base, digits, output_base):
    if input_base < 2:
        raise ValueError("input base must be >= 2")

    if output_base < 2:
        raise ValueError("output base must be >= 2")

    # Validate digits
    for value in digits:
        if value < 0 or value >= input_base:
            raise ValueError("all digits must satisfy 0 <= d < input base")

    if not digits:
        return [0]

    # Convert input to decimal
    size = len(digits)
    decimal_number = 0

    for index, value in enumerate(digits):
        power = size - index - 1
        decimal_number += value * (input_base ** power)

    if decimal_number == 0:
        return [0]

    # Convert decimal to output base
    result = []

    while decimal_number > 0:
        remainder = decimal_number % output_base
        result.append(remainder)
        decimal_number //= output_base

    return result[::-1]
