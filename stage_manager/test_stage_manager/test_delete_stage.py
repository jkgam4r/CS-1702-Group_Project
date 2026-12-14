from main.stage_manager import delete_stage

def setup_file(tmp_path, monkeypatch):
    folder = tmp_path / 'main'
    folder.mkdir()
    file = folder / "Stage_Data.json"
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T29(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_stage('stage 1') == 'stage deleted'

def test_T30(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_stage('stage 2') == 'stage deleted'

def test_T31(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_stage('stage 4') == 'stage not found'

def test_T32(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_stage(51234) == 'invalid input'

def test_T33(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert delete_stage('') == 'invalid input'

def test_T34(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_stage('stage 1') == 'failed to load dict'

def test_T35(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert delete_stage(5) == 'invalid input'