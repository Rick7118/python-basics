
user_name = input("Enter your username: ")
total_bill = float(input("Enter the total bill (in ₹): "))
num_people = int(input("Enter the number of people: "))


amount_per_person = total_bill / num_people
whole_rupee_total = int(total_bill)
whole_rupees_each = whole_rupee_total // num_people
leftover_rupees = whole_rupee_total % num_people


is_big_bill = total_bill > 1000


nickname = None

# 5 & 6. Print all results using f-strings
print(f"\nUsername: {user_name}")
print(f"First character: {user_name[0]}, Last character: {user_name[-1]}, Length: {len(user_name)}")
print(f"Amount per person: ₹{amount_per_person:.2f}")
print(f"Whole rupees per person: ₹{whole_rupees_each}, Leftover: ₹{leftover_rupees}")
print(f"Is big bill: {is_big_bill}")
print(f"Nickname is None: {nickname is None}")

# 7. Why user_name[0] = "X" doesn't work and how to change it:
# Strings in Python are immutable, so you cannot modify individual characters in place
# (attempting user_name[0] = "X" raises a TypeError).
# To get a changed version, build a new string using slicing and concatenation:
# new_name = "X" + user_name[1:]