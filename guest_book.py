from pathlib import Path

path = Path('guest_book.txt')
names = ''

while True:
    name = input('What is your name? ')
    if name.lower() == 'exit':
        break
    names += name + '\n'

path.write_text(names)
