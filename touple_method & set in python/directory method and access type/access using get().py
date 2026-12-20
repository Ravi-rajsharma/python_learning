# directory access .get() method

user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

print("User_details before any changes :- ", user, "\n")

# Accessing values
print("name :- ", user["name"])          # Output: Ravi (Raises KeyError if missing)
print("name :- ", user.get("name"))

print("email :- ", user.get("email"))     # Output: None, if email not found (Safe approach)
print("city :- ", user.get("city", "Not Given"), "\n") # Output: Not Given is fallback value, instead of city

