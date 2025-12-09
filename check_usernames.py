current_users = ['admin', 'Joe', 'bill', 'jared', 'system']
current_users_lowercase = [user.lower() for user in current_users]

new_users = ['phil', 'collin', 'stacy', 'claire', 'joe']

for user in new_users:
    if user in current_users_lowercase:
        print(f"{user}, this name is already taken! Try again!")
    else:
        print(f"Good news! {user} is available!")