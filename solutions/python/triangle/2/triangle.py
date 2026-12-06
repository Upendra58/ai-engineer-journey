"""Determine if a triangle is equilateral, isosceles, or scalene."""


def equilateral(sides):
    """Return True if all three sides are the same length."""
    side1, side2, side3 = sorted(sides)
    return side1 > 0 and side1 + side2 >= side3 and len(set(sides)) == 1


def isosceles(sides):
    """Return True if at least two sides are the same length."""
    side1, side2, side3 = sorted(sides)
    return side1 > 0 and side1 + side2 >= side3 and len(set(sides)) <= 2


def scalene(sides):
    """Return True if all sides are different lengths."""
    side1, side2, side3 = sorted(sides)
    return side1 > 0 and side1 + side2 >= side3 and len(set(sides)) == 3