from pathlib import Path

path = Path('guests.txt')
name = input('What is your name? ')

path.write_text(name)
