unconfirmed_users = ['Jenny', 'Billy', 'Jared']
confirmed_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f"Verifying: {current_user.title()}")
    confirmed_users.append(current_user)

print('')
print(f"We have verified the following users:")
for user in confirmed_users:
    print(user)