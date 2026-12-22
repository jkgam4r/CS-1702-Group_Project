from main.performer_manager import update_performer

def setup_file(tmp_path, monkeypatch):
    folder = tmp_path / 'main'
    folder.mkdir()
    
    file = folder / 'performer_data.json'
    file.write_text('{"performer_name": ["performer name", "genre", "email"], "str": ["str", "str", "str"]}')
    
    monkeypatch.chdir(tmp_path)
    
def test_T36(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer(['performer name', 'genre', 'email']) == 'performer updated'
    
def test_T37(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer(['str', 'str', 'str']) == 'performer updated'
    
def test_T38(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer(['performer name 2', 'rock', 'email.com']) == 'performer not found'
    
def test_T39(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer(12345) == 'invalid input'
    
def test_T40(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer([]) == 'invalid input'
    
def test_T41(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_performer(['performer name', 'genre']) == 'invalid input'

def test_T42(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_performer(['performer 2', 'rock', 'email.com']) == 'failed to load error'
    
def test_T43(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_performer(2) == 'invalid input'
