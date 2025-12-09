from employee import Employee
import pytest

@pytest.fixture
def test_employee():
    test_employee = Employee('first','last',5000)
    return test_employee

def test_give_default_raise(test_employee):
    """Does the default raise method work?"""
    test_employee.give_raise()
    assert test_employee.salary == 10000

def test_give_custom_raise(test_employee):
    """Does a custom raise method work?"""
    test_employee.give_raise(10000)
    assert test_employee.salary == 15000