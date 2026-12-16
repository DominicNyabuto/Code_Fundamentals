print("GPA CALCULATOR")
print("Enter a letter grade for each subject, one per line")
print("Press Enter on a blank line to end the input process")
print("Valid grades: A+, A, A-, B+, B, B-, C+, C, C-, D+, D, F")

# dictionary variable (made from the <class 'dict'> in Python installation modules) to store the mapping of letter grade to numerical score

points = {
	'A+': 4.0, 'A': 3.67, 'A-': 3.33,
	'B+':3.33, 'B': 3.0, 'B-': 2.67,
	'C+': 2.33, 'C': 2.0, 'C-':1.67,
	'D+': 1.33, 'D':1.0, 'F': 0
}

# set variables to hold the count of course and points, both set initially to 0
num_courses = 0
total_points = 0.0

# Set initial state of the 'while' statement to False (is an instance of Python's built-in `bool` class.)
done = False
while not done:
    # .strip() handles accidental spaces; .upper() allows lowercase input like 'a+'
    grade = input().strip().upper()
    if grade == '':
        done = True
    elif grade not in points:
        print(f"Unknown grade '{grade}' being ignored")
    else:
        num_courses += 1
        total_points += points[grade]

if num_courses > 0:
    gpa = total_points / num_courses
    print(f"Your GPA is {gpa:.2f}")
else:
    print("No valid grades were entered.")




### OUTPUTS:
# GPA CALCULATOR
# Enter a letter grade for each subject, one per line
# Press Enter on a blank line to end the input process
# Valid grades: A+, A, A-, B+, B, B-, C+, C, C-, D+, D, F
# a
# a
# b
# b-
# b+
# bb
# Uknown grade 'BB' being ignored
# c
# c+

# Your GPA is 2.95
