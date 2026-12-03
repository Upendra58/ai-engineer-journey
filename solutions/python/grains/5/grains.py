"""
If number is not in between 1 and 64 throwing a value error 
return the number with equation 2 to the power of (number -1)
2**0 = 1, 2**1 = 2, 2**2 = 4 2**3 = 8 and so on up t 64th square as 2**(64-1)
"""

def square(number):
    
    if not 1 <=number<=64:
        raise ValueError("square must be between 1 and 64")
    return 2 ** (number-1)

"""
the total is sum of all 64 square from 1 to 64,
the range is taken as (1,65), 65 is exclusive, so the total will be as
square(1)+square(2)+square(3)+.....+square(63)+square(64)
"""
def total():
    return  sum(square(number) for number in range(1, 65))
