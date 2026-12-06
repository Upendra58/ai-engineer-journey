"""Check whether a number is an Armstrong number.

An Armstrong number equals the sum of its digits, each raised
to the power of the number of digits.
"""


def is_armstrong_number(number):
    """Return True if number is an Armstrong number, otherwise False."""
    digits = str(number)
    power = len(digits)

    total = 0
    for digit in digits:
        total += int(digit) ** power

    return total == number
