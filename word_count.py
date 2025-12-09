from pathlib import Path

def count_words(path):
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        pass
        #print(f"Sorry, {path} doesn't exist!")
    else:
        #Count the approxiamate number of words in the file
        words = contents.split()
        num_words = len(words)
        print(f"The file {path} has {num_words} words.")

filenames = ['alice.txt', 'siddhartha.txt' ,'moby_dick.txt']

for filename in filenames:
    path = Path(filename)
    count_words(path)