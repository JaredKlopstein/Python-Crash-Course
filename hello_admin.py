usernames = ['admin', 'joe', 'bill', 'jared', 'system']

#usernames = []
if usernames:
    for username in usernames:
        if username == 'admin':
            print(f"Hello {username}, would you like to see a status report for today?")
        else:
            print(f"Hello {username}, thank you for logging in again.")
else:
    print("Usernames is empty! We need some users!")