from main.performer_manager import getID

def test_T1():
    assert getID('performer') == 'performer'
    
def test_T2():
    assert getID('performer name') == 'performer_name'
    
def test_T3():
    assert getID('p') == 'p'
    
def test_T4():
    assert getID(2) == None
    
def test_T5():
    assert getID('') == None