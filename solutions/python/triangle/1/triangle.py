"""Determine if a triangle is equilateral, isosceles, or scalene."""


def equilateral(sides):
    """Return True if all three sides are the same length."""
    a, b, c = sorted(sides)
    return a > 0 and a + b >= c and len(set(sides)) == 1


def isosceles(sides):
    """Return True if at least two sides are the same length."""
    a, b, c = sorted(sides)
    return a > 0 and a + b >= c and len(set(sides)) <= 2


def scalene(sides):
    """Return True if all sides are different lengths."""
    a, b, c = sorted(sides)
    return a > 0 and a + b >= c and len(set(sides)) == 3