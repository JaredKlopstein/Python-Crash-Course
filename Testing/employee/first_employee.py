from employee import Employee

bob = Employee('bob','smith',10_000)

print(bob.first_name)
print(bob.last_name)
print(bob.salary)

bob.give_raise(10_000)
print(bob.salary)