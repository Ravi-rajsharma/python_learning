# Method Demonstrations Add or Merge with update()

inventory = {"apples": 10, "bananas": 5}
print ("inventory :- ", inventory, "\n")

# 1. Update the dictionary in place
inventory.update({"oranges": 8, "apples": 12}) # Updates existing key and add new key value pair

# Overwrites "apples" and adds "mangoes"
inventory.update({"apples": 12, "mangoes": 6})
"""
print("inventory update :- ", inventory.update)   #instead of this
above line give error like this :- 
inventory update :-  <built-in method update of dict object at 0x000001FC2E742380>
"""
# 2. Print the dictionary variable itself
print("updated inventory :- ", inventory, "\n")    #use this for print updated value

# You can also pass keyword arguments directly
inventory.update(oranges=8)

print("inventory after add oranges :- ", inventory) 

removed_item = inventory.pop("bananas")
print("after removing bananas its value :- ", removed_item, "\n")  # Output: 5
print("final inventory :- ", inventory)     # Output: {'apples': 12, 'oranges': 8}