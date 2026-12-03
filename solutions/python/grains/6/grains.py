"""Calculate grains of wheat on a chessboard.

Square n holds 2 ** (n - 1) grains, so the squares hold
1, 2, 4, 8, ... up to 2 ** 63 on the 64th square.
"""


def square(number):
    """Return the number of grains on the given square (1 to 64)."""
    if not 1 <= number <= 64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number - 1)


def total():
    """Return the total grains on the board.

    range(1, 65) is used because 65 is exclusive, so this adds
    square(1) + square(2) + ... + square(64).
    """
    return sum(square(number) for number in range(1, 65))