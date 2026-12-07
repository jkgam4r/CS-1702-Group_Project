import pytest

from app.main import view_vendor

def test_valid_view_vendor():
    result = view_vendor("Hot Dog Men") # default testing vendor, add this to dict and json when creating them
    assert result == [True, ["Hot Dog Men", "Hot Dogs", "Stage_1"]] # vendor was found successfully, and information shown

def test_boundary_view_vendor():
    result = view_vendor(" ") # no vendor is allowed to have this name but it is a valid string
    assert result == [False, ""] # invalid name for vendor, therefore shouldnt exist, therefore shouldnt be found

def test_erroneous_view_vendor():
    result = view_vendor([1,2,3,4]) # complete wrong data type, to be handled by try except
    assert result == [False, ""] # vendor not found bc they cant be called strings, kinda obvious