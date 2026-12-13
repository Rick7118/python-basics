# Membership check with in / not in
word = "Python"
if "Py" in word:
    print("Starts with Py")

roles = ["admin", "editor"]
if "guest" not in roles:
    print("Access denied")

# Always check None with 'is' or 'is not' (not ==)
nickname = None
if nickname is None:
    print("No nickname set")

# Truthy vs Falsy: False, None, 0, 0.0, "", [] are Falsy; everything else is Truthy
name = ""
if name:
    print(f"Hello, {name}")
else:
    print("Name is empty")    # runs because "" is falsy
