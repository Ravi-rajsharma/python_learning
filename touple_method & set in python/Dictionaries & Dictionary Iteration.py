# Creation
user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

# Accessing values
print("name :- ", user["name"])          # Output: Ravi (Raises KeyError if missing)

print("email :- ", user.get("email"))     # Output: None, if email not found (Safe approach)
print("city :- ", user.get("city", "Not Given")) # Output: Not Given (fallback value, instead of city)

# Add or update
user["email"] = "Ravi@example.com"  # Adds new pair
print("after email add :- ", user["email"])

print("after email add :- ", user)
user["age"] = 31                   # Updates existing key

print ("User :- ", user,"\n")

# 1. Iterating over keys (Default behavior)
for key in user:
    print("key :- ", key)

# 2. Iterating over values
for value in user.values():
    print("value :- ", value)

# 3. Iterating over both (Unpacking key-value pairs)
for key, value in user.items():
    print("key & value :- ", f"{key}: {value}")

# Method Demonstrations
inventory = {"apples": 10, "bananas": 5}
print ("inventory :- ", inventory)

inventory.update({"oranges": 8, "apples": 12}) # Updates apples, adds oranges
print("inventory update :- ", inventory.update)

removed_item = inventory.pop("bananas")
print(removed_item)  # Output: 5
print(inventory)     # Output: {'apples': 12, 'oranges': 8}