from main.stage_manager import delete_Stage

def setup_file(tmp_path, monkeypatch):
    file = tmp_path / "Stage_Data.json"
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T29(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_Stage('stage 1') == 'Stage deleted'

def test_T30(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_Stage('stage 2') == 'Stage deleted'

def test_T31(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_Stage('stage 4') == 'Stage not found'

def test_T32(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_Stage(51234) == 'Invalid input'

def test_T33(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_Stage('') == 'Invalid input'

def test_T34(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_Stage('stage 1') == 'Failed to load dict'

def test_T35(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_Stage(5) == 'Invalid input'