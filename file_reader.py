from pathlib import Path

path = Path('pi_digits.txt')
contents = path.read_text()

lines = contents.splitlines()
pi_str = ''
for line in lines:
    pi_str += line.lstrip()

print(pi_str)
print(len(pi_str))