glossary = {
    'string': 'A sequence of characters enclosed in quotes',
    'number': 'A numerical value, integer or float',
    'dictionary': 'A collection of key-value pairs in curly braces',
    'list': 'An ordered collection of items in square brackets',
    'for loop': 'A loop iterating over a sequence using the "for" keyword',
    'tuple': 'An immutable ordered collection in parentheses',
    'set': 'An unordered collection of unique items in curly braces',
    'function': 'A reusable block of code defined with "def"',
    'boolean': 'A value representing True or False',
    'variable': 'A named storage location for data'
}

keys_list = list(glossary.keys())

#print(f"{keys_list[0]} : means {glossary['string']}")
#print(f"{keys_list[1]} : means {glossary['number']}")
#print(f"{keys_list[2]} : means {glossary['dictionary']}")
#print(f"{keys_list[3]} : means {glossary['list']}")
#print(f"{keys_list[4]} : means {glossary['for loop']}")


for word, definition in glossary.items():
    print(f"{word}: {definition}")