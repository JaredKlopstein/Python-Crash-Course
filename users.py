from user import User
from admin import Admin

# Create a User instance for Jared
jared = User('Jared', 'Klopstein', 'jared@gmail.com', 20, 'USA')

# Call methods to display user info and greeting
jared.describe_user()
jared.greet_user()

# Call methods to increment and reset login attempts
jared.incremenet_login_attempts()
jared.incremenet_login_attempts()
jared.incremenet_login_attempts()
jared.incremenet_login_attempts()
print(jared.login_attempts)

jared.reset_login_attempts()
print(jared.login_attempts)

# Create admin user and show privileges
admin = Admin('admin', 'main', 'admin@google.com', 21, 'USA')
admin.privileges.show_privileges()