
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