#print up to and including 20
for num in range(21):
    print(num)

#one million 
numbers = list(range(1_000_001))
##commented out for time saving
#for number in numbers:
#    print(number)

print(min(numbers))
print(max(numbers))
print(sum(numbers))

list_of_nums = list(range(1,20,2))
for item in list_of_nums:
    print(item)

print("\n")
list_of_threes = list(range(3,31,3))
for item in list_of_threes:
    print(item)

cubes = []
for value in range(1,11):
    cubes.append(value**3)

for cube in cubes:
    print(cube)

cubes = [value**3 for value in range(1,11)]
print(cubes)