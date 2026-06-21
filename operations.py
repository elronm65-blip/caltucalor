
"""
מודול operations
================
מכיל פעולות חשבון בסיסיות: חיבור, חיסור, כפל, חילוק.
"""
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
#"""מכפיל שני מספרים"""
    return a * b

def divide(a, b):
#"""מחלק שני מספרים"""#
    if b == 0:
        print("!שגיאה: אי אפשר לחלק באפס")
        return
    return a / b