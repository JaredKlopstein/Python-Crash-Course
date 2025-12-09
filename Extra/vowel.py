string = "The CIA had already moved to fire more than a dozen officers for working on diversity issues last month, in what amounted to an initial round of mass firings at the agency. Those officers challenged their dismissal in court but were rebuffed by a federal judge who ruled last week that CIA Director John Ratcliffe had the right to fire officers at will."
words = string.split()
vowels = ['A', 'a', 'E', 'e', 'I', 'i', 'O', 'o', 'U', 'u']
new_words = []

for word in words:
    if word[0] in vowels:
        new_words.append(word.strip('.'))

new_string = ' '.join(new_words)
print(new_string)

char_list = list(new_string)
char_list.reverse()
print(''.join(char_list))