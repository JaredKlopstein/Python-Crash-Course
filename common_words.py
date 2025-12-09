from pathlib import Path

def count_words(word,path):
    path = Path(path)
    try:
        contents = path.read_text(encoding='utf-8')
    except FileNotFoundError:
        print(f"{path} does not exist, so we can't count!")
    else:
        print(f"{word} appears {contents.lower().count(word)} times in {path}")

count_words('help','alice.txt')
count_words('cat','alice.txt')

while True:
    word = input("Enter a word to search for: ")
    file = input("Enter a file to search: ")
    count_words(word,file)