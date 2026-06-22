

# קובץ ראשי
# גרסה 3.0 - אינטראקטיבי
from stats import calculate_median
from advanced import power, square_root,factorial
from operations import add, divide, multiply, subtract
from ui import get_number, show_menu

print("ברוכים הבאים למחשבון!")
print("====================")

while True:
    choice = show_menu()

    if choice == "0":
        print("להתראות!")
        break

    # עבור פעולות 1 עד 5 נקלטים שני מספרים
    if choice in ["1", "2", "3", "4", "5"]:
        num1 = get_number("הכנס מספר ראשון: ")
        num2 = get_number("הכנס מספר שני: ")

        if choice == "1":
            print(f"תוצאה: {add(num1, num2)}")
        elif choice == "2":
            print(f"תוצאה: {subtract(num1, num2)}")
        elif choice == "3":
            print(f"תוצאה: {multiply(num1, num2)}")
        elif choice == "4":
            print(f"תוצאה: {divide(num1, num2)}")
        elif choice == "5":
            print(f"תוצאה: {power(num1, num2)}")

    # עבור פעולת שורש (6) נקלט מספר אחד בלבד
    elif choice == "6":
        num = get_number("הכנס מספר: ")
        print(f"תוצאה: {square_root(num)}")
    elif choice == "7":
        num = get_number("הכנס מספר: ")
        print(f"תוצאה: {factorial(num)}")
    elif choice == "8"
        user_input = input("הכנס רשימה של מספרים עם פסיקים בין מספר למספר")
        numbers_list = [float(x.strip()) for x in user_input.split(",") if x.strip()]
        print(f"{calculate_median(numbers_list)}median of numbers")

    else:
        print("אפשרות לא חוקית, נא לבחור שוב מהתפריט.")