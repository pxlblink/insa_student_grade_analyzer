def is_number(num):
    try:
        float(num)
    except ValueError:
        return False
    else:
        return True


def is_valid_mark(mark):
    if not is_number(mark):
        return False

    mark = float(mark)
    return not (mark < 0 or mark > 100)


def get_mark(input_text):
    mark = input(input_text)

    while not is_valid_mark(mark):
        print("Please enter a valid mark")
        mark = input(input_text)

    return float(mark)


def average_of_three(a, b, c):
    return (a + b + c) / 3


def average_to_grade(average):
    if average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    else:
        return "F"


name = input("Enter you name: ")
mark1 = get_mark("Enter mark for subject 1: ")
mark2 = get_mark("Enter mark for subject 2: ")
mark3 = get_mark("Enter mark for subject 3: ")

average = average_of_three(mark1, mark2, mark3)
grade = average_to_grade(average)

print(f"\nHello {name}.")
print(f"Your average mark is {round(average)}")
print(f"Your grade is {grade}")
if grade != "F":
    print("You passed.")
else:
    print("You failed.")
