text_messages = ['hello', 'hi there', "what's up", 'how are you?', 'you awake?']
sent_messages = []
def print_messages(text_messages):
    for text in text_messages:
        print(text)

#print_messages(text_messages)

def send_messages(text_messages,sent_messages):
    while text_messages:
        current_message = text_messages.pop()
        print(f"Sending: {current_message}")
        sent_messages.append(current_message)

#send_messages(text_messages,sent_messages)
print(text_messages)
print(sent_messages)

send_messages(text_messages[:],sent_messages)
print(text_messages)
print(sent_messages)