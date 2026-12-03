"""Calculate the steps needed to reach 1 using the Collatz Conjecture.

If the number is even, divide it by 2. If it is odd, multiply it
by 3 and add 1. Repeat until the number reaches 1, counting each step.
"""


def steps(number):
    """Return the number of steps it takes to reach 1.

    Raises a ValueError if number is not a positive integer.
    """
    if number < 1:
        raise ValueError("Only positive integers are allowed")

    count = 0
    while number > 1:
        if number % 2 == 0:
            number = number // 2
        else:
            number = number * 3 + 1
        count += 1
    return count