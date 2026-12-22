from main.performer_manager import add_performer

def setup_file(tmp_path, monkeypatch):
    folder = tmp_path / 'main'
    folder.mkdir()
    
    file = folder / 'performer_data.json'
    file.write_text('{"performer_name": ["performer name", "genre", "email"], "str": ["str", "str", "str"]}')
    
    monkeypatch.chdir(tmp_path)
    
def test_T21(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer(['green day', 'pop-rock', 'greenday@gmail.com']) == 'new performer added'
    
def test_T22(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer(['Maroon 5', 'pop', 'maroon5@gmail.com']) == 'new performer added'
    
def test_T23(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer(['performer name', 'rock', 'email.com']) == 'performer name taken'
    
def test_T24(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer(12345) == 'invalid input'
    
def test_T25(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer([]) == 'invalid input'
    
def test_T26(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_performer(['Arctic Monkeys', 'Pop']) == 'invalid input'

def test_T27(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_performer(['green day', 'pop-rock', 'greenday@gmail.com']) == 'load data error'
    
def test_T28(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_performer(2) == 'invalid input'