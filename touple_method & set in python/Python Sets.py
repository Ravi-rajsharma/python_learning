# Creation
unique_numbers = {1, 2, 3, 3, 4}  # Duplicate '3' is auto-removed
print("unique_numbers :- ", unique_numbers)

empty_set = set()                 # Note: {} creates an empty dictionary, not a set!
print ("empty_set :- ", empty_set)

# Basic operations
unique_numbers.add(5)          # Adds an element
print ("unique_numbers after add 5 :- ", unique_numbers)

unique_numbers.remove(2)       # Removes 2; raises KeyError if 2 is missing
print("unique_numbers after remove 2 :- ", unique_numbers)

unique_numbers.discard(9)      # Removes 9; safely ignores if missing
print("unique_numbers after discard & ignore 9 :- ", unique_numbers)

unique_numbers.discard(1)      
print("unique_numbers after discard 1 :- ", unique_numbers)