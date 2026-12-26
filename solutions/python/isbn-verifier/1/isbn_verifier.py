
def is_valid(isbn):
    isbn = isbn.strip()
    isbn = isbn.replace("-", "")
    if len(isbn) != 10:
        return False
    if not isbn[:9].isdigit():
        return False
    if isbn[-1].isdigit():
        last_digit = int(isbn[-1])
    elif isbn[-1] == "X":
        last_digit = 10
    else:
        return False
    total = 0
    for number in range(10):
        weight = 10 - number
        if number == 9:
            digit = last_digit
        else:
            digit = int(isbn[number])
        total += digit * weight

    return total % 11 == 0
