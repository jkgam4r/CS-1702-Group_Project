from main.performer_manager import delete_performer

def setup_file(tmp_path, monkeypatch):
    folder = tmp_path / 'main'
    folder.mkdir()
    
    file = folder / 'performer_data.json'
    file.write_text('{"performer_name": ["performer name", "genre", "email"], "str": ["str", "str", "str"]}')
    
    monkeypatch.chdir(tmp_path)
    
def test_T29(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_performer('performer name') == 'Performer Deleted'
    
def test_T30(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_performer('str') == 'Performer Deleted'
    
def test_T31(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_performer('performer name 2') == 'performer not found'
    
def test_T32(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_performer(12345) == 'invalid input'
    
def test_T33(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_performer('') == 'invalid input'
    
def test_T34(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_performer('performer name') == 'failed to load error'
    
def test_T35(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_performer(2) == 'invalid input'