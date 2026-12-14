from main.stage_manager import add_stage

def setup_file(tmp_path, monkeypatch):
    
    folder = tmp_path / 'main'
    
    folder.mkdir()
    
    file = folder / 'Stage_Data.json'
    
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T21(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 3', 500, 'Liverpool']) == 'new stage added'

def test_T22(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 4', 200, 'London']) == 'new stage added'

def test_T23(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 1', 200, 'Liverpool']) == 'stage name taken'

def test_T24(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(51234) == 'invalid input'

def test_T25(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage([]) == 'invalid input'

def test_T26(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 3', 500]) == 'invalid input'

def test_T27(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_stage(['stage 3', 500, 'Liverpool']) == 'load data error'

def test_T28(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_stage(5) == 'invalid input'