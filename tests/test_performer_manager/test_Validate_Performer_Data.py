from main.performer_manager import Validate_Performer_Data

def test_T6():
    assert Validate_Performer_Data(['performer name','genre','email']) == 'valid input'

def test_T7():
    assert Validate_Performer_Data(['Esdeekid', 'rap', 'example@email.com']) == 'valid input'
    
def test_T8():
    assert Validate_Performer_Data([2]) == 'invalid input'
    
def test_T9():
    assert Validate_Performer_Data('bruh') == 'invalid input'
    
def test_T10():
    assert Validate_Performer_Data([]) == 'invalid input'

def test_T11():
    assert Validate_Performer_Data(['performer', 12, 'str']) == 'invalid input'
    
def test_T12():
    assert Validate_Performer_Data([1, 2, 3, 4, 5]) == 'invalid input'
        
def test_T13():
    assert Validate_Performer_Data(['performer name', 'famous', 'genre', 'email']) == 'invalid input'