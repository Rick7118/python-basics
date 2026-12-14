# 1. TRAP: Accessing a missing key with [] crashes with KeyError
user = {"name": "Rick"}
# print(user["email"])             # KeyError: 'email'
print(user.get("email", "none"))   # none (safe alternative)

# 2. TRAP: Modifying a dict's size while looping over it raises RuntimeError
prices = {"apple": 50, "banana": 20, "avocado": 120}
# for item in prices:
#     if prices[item] < 30:
#         del prices[item]         # RuntimeError: dictionary changed size during iteration

# Fix: iterate over a snapshot list(prices.keys()) or build a new dict
for item in list(prices.keys()):
    if prices[item] < 30:
        del prices[item]
print(prices)                      # {'apple': 50, 'avocado': 120}

# 3. TRAP: Aliasing (=) vs .copy()
original = {"a": 1}
alias = original
alias["a"] = 99
print(original)                    # {'a': 99} <- changed too!

clone = original.copy()
clone["a"] = 500
print(original)                    # {'a': 99} <- unchanged

# 4. TRAP: Keys must be hashable (immutable types like str, int, tuple)
# bad = {[1, 2]: "value"}          # TypeError: unhashable type: 'list'
good = {(1, 2): "grid cell"}
print(good[(1, 2)])                # grid cell
