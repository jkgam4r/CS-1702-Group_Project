from main.performer_manager import view_performer

def test_T14():
    assert view_performer('performer name') == ['performer name','genre', 'email']
    
def test_T15():
    assert view_performer('str') == ['str','str','str']
    
def test_T16():
    assert view_performer('performer name 2') == 'performer not found'

def test_T17():
    assert view_performer(12345) == 'invalid input'
    
def test_T18():
    assert view_performer('') == 'invalid input'
    
def test_T19(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert view_performer('Performer Name') == 'Failed to load data'
    
def test_T20(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert view_performer(5) == 'invalid input'