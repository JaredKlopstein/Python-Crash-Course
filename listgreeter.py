names = ['sam', 'jordan', 'jared', 'will']

def greeter(names):
    for name in names:
        print(f"Hello {name.title()}")

greeter(names)

names.append('billy')
print('')
greeter(names)

print('')
names.pop()
greeter(names)