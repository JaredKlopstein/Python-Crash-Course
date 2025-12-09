my_list = [
    "apple", "banana", "cherry", "date", "elderberry",
    "fig", "grape", "honeydew", "kiwi", "lemon",
    "mango", "nectarine", "orange", "peach", "pear",
    "plum", "quince", "raspberry", "strawberry", "tangerine"
]

print("This is a list of fruits!")
print(my_list)
print(f"The first fruit in the list is {my_list[0]}")
print(f"The last fruit in the list is {my_list[-1]}")
print("Let's add one more to the list")
my_list.append("blueberry")
print("This is the new list of fruits!")
print(my_list)
print("Let's add one more to the front of the list")
my_list.insert(0, "pineapple")
print("This is the new list of fruits!")
print(my_list)
print("We don't like that, let's remove it")
del my_list[0]
print("This is the new list of fruits!")
print(my_list)
print("We don't like the last one either, let's remove that now")
my_list.pop()
print("If we have orange in the list, let's remove it")
my_list.remove("orange")
print("This is the new list of fruits!")
print(my_list)
print("let's sort the list in a couple ways")
print(sorted(my_list))
print(sorted(my_list, reverse=True))
my_list.reverse()
print(my_list)
print(f"There are {len(my_list)} fruits in the list")
