# 1. Packing & Unpacking: assign tuple items directly to separate variables
person = ("Rick", 21, "Python")     # packing (parentheses are even optional)
name, age, topic = person           # unpacking (number of variables must match)

print(name)                         # Rick
print(age)                          # 21
print(topic)                        # Python

# 2. Swapping two variables cleanly without a temporary variable
a = 5
b = 10
a, b = b, a
print(a, b)                         # 10 5

# 3. Starred (*) unpacking: capture remaining items into a list
scores = (95, 88, 76, 70)
top, *middle, lowest = scores
print(top)                          # 95
print(middle)                       # [88, 76] (always a list)
print(lowest)                       # 70

# 4. Ignoring unwanted values with _ (convention for "unused")
x, _, z = (1, 999, 3)
print(x, z)                         # 1 3
