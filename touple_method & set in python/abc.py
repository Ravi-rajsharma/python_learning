# directory Creation

user = {
    "name": "Ravi",
    "age": 22,
    "role": "Admin"
}

print("User_details before any changes :- ", user, "\n")

# Accessing values
print("name :- ", user["name"])          # Output: Ravi (Raises KeyError if missing)

print("email :- ", user.get("email"))     # Output: None, if email not found (Safe approach)
print("city :- ", user.get("city", "Not Given"), "\n") # Output: Not Given is fallback value, instead of city

# Add or update
user["email"] = "Ravi@example.com"  # Adds new pair
print("user_email :- ", user["email"])

print("user_details after email add :- ", user)

user["age"] = 31  # Updates existing key_value
print ("User_details after age update :- ", user, "\n")
