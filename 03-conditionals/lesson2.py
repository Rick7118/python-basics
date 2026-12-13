age = 16

if age >= 18:
    print("You can vote")
else:
    print("Too young to vote")


# Multiple branches with elif (checked top to bottom, stops at first True)
score = 82

if score >= 90:
    print("Grade: A")
elif score >= 75:
    print("Grade: B")     # runs this one
elif score >= 60:
    print("Grade: C")
else:
    print("Grade: F")
