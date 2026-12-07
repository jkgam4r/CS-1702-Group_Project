import pytest

from app.main import update_vendor

def test_valid_update_vendor():
    try:
        result = update_vendor("Hot Dog Men", ["Vegan Hot Dogs", "Stage_2"]) # expected and valid values
        assert result == True # values updated successfully
    finally:
        update_vendor("Hot Dog Men", ["Hot Dogs", "Stage_1"]) # test should pass, changing the data back

def test_boundary_update_vendor():
    result = update_vendor(" ", ["Jacket Potatoes", "Stage_3"]) # vendors cannot be called this, therefore shouldnt exist, therefore shouldnt be found
    assert result == False # no vendor found to update values for

def test_erroneous_update_vendor():
    result = update_vendor([1,2,3,4], "hello") # completely invalid arguments
    assert result == False # a vendor cant be called a list, so wont be found