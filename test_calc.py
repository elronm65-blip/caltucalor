"""בדיקות למחשבון"""

from advanced import power, square_root
from operations import add, divide, multiply, subtract

# בדיקות פעולות בסיסיות
assert add(2, 3) == 5, "בדיקת חיבור נכשלה"
assert subtract(10, 4) == 6, "בדיקת חיסור נכשלה"
assert multiply(3, 4) == 12, "בדיקת כפל נכשלה"
assert divide(20, 4) == 5, "בדיקת חילוק נכשלה"

# בדיקות פעולות מתקדמות
assert power(2, 3) == 8, "בדיקת חזקה נכשלה"
assert square_root(16) == 4, "בדיקת שורש נכשלה"

print("כל הבדיקות עברו בהצלחה! ✔")