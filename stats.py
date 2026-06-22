"""
מודול stats
============
פונקציות סטטיסטיות בסיסיות.
"""


def average(numbers):
    """מחשב ממוצע של רשימת מספרים"""
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def find_max(numbers):
    """מוצא את המספר הגדול ביותר"""
    if not numbers:
        return None
    return max(numbers)


def find_min(numbers):
    """מוצא את המספר הקטן ביותר"""
    if not numbers:
        return None
    return min(numbers)


def calculate_median(numbers):
    if not numbers:
        return None

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 != 0:
        return sorted_numbers[mid]
    else:
        return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2


