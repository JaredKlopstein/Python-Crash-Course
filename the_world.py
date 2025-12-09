places = ['mexico', 'japan', 'england', 'dubai', 'ireland']
#original
print(places)
#sorted alphabetically
print(sorted(places))
#original
print(places)
#sorted alphabetically in reverse
print(sorted(places, reverse=True))
#original
print(places)
#sorted and not changeable
places.reverse()
print(places)
#sorted back to original
places.reverse()
print(places)
#sorted
places.sort()
print(places)
#sorted in reverse
places.sort(reverse=True)
print(places)

