from pathlib import Path

def pet_reader(path):
    try:
        contents = path.read_text()
    except FileNotFoundError:
        #print(f"{path} not found")
        pass
    else:
        names = contents.split()
        for name in names:
            print(name)

filenames = ['dogs.txt', 'cats.txt']

for filename in filenames:
    path = Path(filename)
    pet_reader(path)