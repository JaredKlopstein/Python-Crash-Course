favorite_languages = {
    'jen' : 'python',
    'sarah' : 'c',
    'edward' : 'rust',
    'phil' : 'python',
}

pollers = ['jen', 'sam', 'eric', 'erica', 'robert', 'edward']

for name in pollers:
    print(f"Hi, {name.title()}!")

    if name in favorite_languages.keys():
        print('\tThanks for taking our poll!')
    else:
        print('\tYou should take our poll!')

choices = set(favorite_languages.values())

print(f"\nThese languages were picked:")
for choice in choices:
    print(choice)
