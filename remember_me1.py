from pathlib import Path
import json

def get_stored_user_info(path):
    """Get stored userinfo if available"""
    if path.exists():
        contents = path.read_text()
        user_info = json.loads(contents)
        return user_info
    else:
        return None

def get_new_user_info(path):
    """Prompt user for username"""
    path = Path('user_info.json')
    user_info = {}
    user_info['username'] = input('What is your name? ')
    user_info['age'] = input("what is your age? ")
    user_info['state'] = input("What state do you live in? ")
    contents = json.dumps(user_info)
    path.write_text(contents)
    return user_info

def greet_user():
    """Greet the user by name."""
    path = Path('user_info.json')
    user_info = get_stored_user_info(path)
    if user_info:
        if input(f"Are you {user_info['username']}? Answer Yes or No.").lower() == "yes":
            print(f"Welcome back, {user_info['username']}")
        else:
            user_info = get_new_user_info(path)
            print(f"We will remember you next time, {user_info['username']}")
    else:
        user_info = get_new_user_info(path)
        print(f"We will remember you next time, {user_info['username']}")
    print(f"You are {user_info['age']} years old and live in {user_info['state']}")

greet_user()
