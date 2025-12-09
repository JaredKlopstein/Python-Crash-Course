# Define a User class to store and manage user information
class User:
    # Initialize user attributes
    def __init__(self, first_name, last_name, email, age, location):
        self.first_name = first_name            # Store first name
        self.last_name = last_name              # Store last name
        self.email = email                      # Store email
        self.age = age                          # Store age
        self.location = location                # Store location
        self.login_attempts = 0                 # Store login attempts

    # Print a description of the user
    def describe_user(self):
        print(f"{self.first_name} {self.last_name} is {self.age} years old,"
              f" located in {self.location}, and their email is {self.email}")
    
    # Greet the user by name
    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}!")
    
    # Increments number of login attempts by 1
    def incremenet_login_attempts(self):
        self.login_attempts += 1

    # Resets login attempts to 0
    def reset_login_attempts(self):
        self.login_attempts = 0

