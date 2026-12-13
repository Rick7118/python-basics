user_name = input("Enter username: ")
mark1 = float(input("Enter mark1: "))
mark2 = float(input("Enter mark2: "))

average_marks = (mark1 + mark2)/2

print(f"Username is {user_name} and their average is {average_marks}")


marks = [mark1,mark2]

backup = marks.copy()

marks.append(45)

user_name = input("Enter username: ")
mark1 = float(input("Enter mark1: "))
mark2 = float(input("Enter mark2: "))

average_marks = (mark1 + mark2)/2

print(f"Username is {user_name} and their average is {average_marks}")


marks = [mark1,mark2]

backup = marks.copy()

marks.append(45)

print(marks) #it now points to a new object which is a list with three values
print(backup) #it points to the previous object

