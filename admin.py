from user import User

# Define an Admin class to store and manage admin user information
class Admin(User):

    # Initialize user attributes
    def __init__(self, first_name, last_name, email, age, location):
        super().__init__(first_name, last_name, email, age, location)
        self.privileges = Privileges()
    

#Define privilege class
class Privileges:

    def __init__(self,privileges=['can post', 'can delete post', 'can ban user']):
        self.privileges = privileges

    # Print a description of the user privileges
    def show_privileges(self):
        print('Here is a list of privileges for admins')
        for privilege in self.privileges:
            print(f"\t{privilege}")
