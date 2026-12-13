# while runs as long as the condition is True
count = 1

while count <= 5:
    print(count)
    count += 1    # without this, it becomes an infinite loop!


# while True + break: common pattern for keeping a loop running until a condition
attempts = 0
while True:
    attempts += 1
    print(f"Try #{attempts}")
    if attempts == 3:
        print("Done")
        break
