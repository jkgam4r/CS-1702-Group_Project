import pytest

from app.main import delete_vendor, add_vendor

def test_valid_delete_vendor():
    try:
        result = delete_vendor("Hot Dog Men", True) # valid vendor with confirmation
        assert result == True # vendor deleted successfully
    finally:
        print()
        add_vendor("Hot Dog Men", "Hot Dogs", "Stage_1") # the test should pass, so need to put the vendor back

def test_boundary_delete_vendor():
    result = delete_vendor("Hot Dog Men", False) # valid vendor name, invalid confirmation tho
    assert result == False # vendor not deleted

def test_erroneous_delete_vendor():
    result = delete_vendor([1,2,3,4], [1,2,3,4]) # completely invalid arguments
    assert result == False # vendor not deleted