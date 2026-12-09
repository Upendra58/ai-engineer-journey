def score(x, y):
    total = x**2 + y**2
    if total <= 1**2:
        return 10
    if total <= 5**2:
        return 5
    if total <= 10 **2:
        return 1
    return 0
    
