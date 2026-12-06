"""Check whether a year is a leap year.

A year is a leap year if it is divisible by 4, unless it is divisible
by 100, in which case it must also be divisible by 400.
"""


def leap_year(year):
    """Return True if year is a leap year, otherwise False."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)