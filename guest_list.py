guests = ['Albert Einstein', 'Mac Miller', 'Martin Luther King']
print("\n")
print(f"{guests[0]}, you are invited to dinner!")
print(f"{guests[1]}, you are invited to dinner!")
print(f"{guests[2]}, you are invited to dinner!")

print(f"\nOh no! {guests[0]} can't make it!")
guests[0] = 'Roger Rabbit'
print(f"{guests[0]}, you are invited to dinner!")
print(f"{guests[1]}, you are invited to dinner!")
print(f"{guests[2]}, you are invited to dinner!")
print("We found a bigger table! More invites to come!")
guests.insert(0, 'Paul Molitor')
guests.insert(2, 'Jessie James')
guests.append('Barack Obama')
print(guests)

for guest in guests:
    print(f"{guest}, you are invited to dinner!")

print("Oh no, the table broke on the way here! I can only invite 2 guests!")
popped_guest = guests.pop()
print(f"Sorry {popped_guest}, I have to uninvite you from the dinner!")
popped_guest = guests.pop()
print(f"Sorry {popped_guest}, I have to uninvite you from the dinner!")
popped_guest = guests.pop()
print(f"Sorry {popped_guest}, I have to uninvite you from the dinner!")
popped_guest = guests.pop()
print(f"Sorry {popped_guest}, I have to uninvite you from the dinner!")

print(f"{guests[0]}, you are still invited to dinner!")
print(f"{guests[1]}, you are still invited to dinner!")
print(f"There are {len(guests)} guests")

del guests[0]
del guests[0]
print(guests)

print(f"There are {len(guests)} guests")