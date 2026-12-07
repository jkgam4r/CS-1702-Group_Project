import pytest

from app.main import add_vendor, delete_vendor

def test_valid_add_vendor():
    try:
        result = add_vendor("Burger Bros", "Burgers", "Stage_1") # expected values
        assert result == True # vendor was added successfully
    finally:
        delete_vendor("Burger Bros", True) # test should pass, deleting vendor so the test can be run again

def test_boundary_add_vendor():
    result = add_vendor(" ", " ", " ") # unexpected values
    assert result == False # names have to contain characters

def test_erroneous_add_vendor():
    result = add_vendor(1, None, [1,2,3,4]) # someone trying to break the program
    assert result == False # invalid data, None should give a type error i think and the list is just ridiculous lol