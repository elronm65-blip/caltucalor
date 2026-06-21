
"""
מודול advanced
==============
מכיל פעולות חשבון מתקדמות: חזקה, שורש, מודולו.
"""

def power(base, exponent):

    """העלאה בחזקה"""
    return base ** exponent

def square_root(n):
    if n < 0:
        print("!שגיאה: אין שורש למספר שלילי")
    return n ** 0.5

def modulo(a, b):
    return a % b


def factorial(n):
    """מחשב עצרת של מספר"""
    if n < 0:
        print("שגיאה: אין עצרת למספר שלילי!")
        return None

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result