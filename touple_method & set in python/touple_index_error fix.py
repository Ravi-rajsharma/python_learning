# touple method index error and its solution

fruits = ("apple", "banana", "cherry")
# position = fruits.index("orange")  # Raises ValueError: tuple.index(x): x not in tuple, scenario1

# solutions
search_item = "orange"

if search_item in fruits:
    position = fruits.index(search_item)
    print(f"Found at index: {position}")
else:
    print(f"'{search_item}' is not in the tuple.")

colors = ("red", "green", "blue")  # Length is 3
# print(colors[3])  # ❌ Raises IndexError: tuple index out of range, scenario 2

# solutions
index_to_access = 3

if index_to_access < len(colors):
    print(colors[index_to_access])
else:
    print(f"Index {index_to_access} is invalid. Max valid index is {len(colors) - 1}.")

numbers = (10, 20, 30)
# print(numbers(1))  # ❌ Raises TypeError: 'tuple' object is not callable, scenario 3

# solutions
print("numbers :- ", numbers)

# 1.print(t.index(3)) 2.print(t.index[3])   # these two are also TypeError in touple method index

print("index 0 in numbers :- ", numbers[0])  # Output: 20
print("index 1 in numbers :- ", numbers[1])  # Output: 20