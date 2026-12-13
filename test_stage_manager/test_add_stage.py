from main.stage_manager import add_stage

def setup_file(tmp_path, monkeypatch):
    file = tmp_path / 'Stage_Data.json'
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T21(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 3', 500, 'Liverpool']) == 'New stage added'

def test_T22(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 4', 200, 'London']) == 'New stage added'

def test_T23(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 1', 200, 'Liverpool']) == 'Stage name taken'

def test_T24(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(51234) == 'Invalid Input'

def test_T25(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage([]) == 'Invalid Input'

def test_T26(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert add_stage(['stage 3', 500]) == 'Invalid Input'

def test_T27(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_stage(['stage 3', 500, 'Liverpool']) == 'Load data error'

def test_T28(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert add_stage(5) == 'Invalid Input'