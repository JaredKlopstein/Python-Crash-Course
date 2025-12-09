numbers = list(range(1,11))
print(numbers)
print("The first three items in the list are: ")
print(numbers[:3])

print("The middle three items in the list are: ")
print(numbers[(len(numbers) // 2) - 1:(len(numbers) // 2) + 2])

print("The first three items in the list are: ")
print(numbers[-3:])
