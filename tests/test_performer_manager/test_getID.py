from main.performer_manager import getID

def test_T1():
    assert getID('Performer') == 'Performer'
    
def test_T2():
    assert getID('Performer Name') == 'Performer_Name'
    
def test_T3():
    assert getID('performer') == 'performer'
    
def test_T4():
    assert getID(5) == None
    
def test_T5():
    assert getID('') == None