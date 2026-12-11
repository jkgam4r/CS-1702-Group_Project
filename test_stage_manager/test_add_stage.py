from main.stage_manager import Add_stage

def setup_file(tmp_path, monkeypatch):
    file = tmp_path / 'Stage_Data.json'
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T21(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert Add_stage(['stage 3', 500, 'Liverpool']) == 'Stage added'

def test_T22(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert Add_stage(5) == 'Invalid input'

def test_T23(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert Add_stage([]) == 'Invalid input'

def test_T24(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert Add_stage(['stage 3', 500, 'Liverpool']) == 'Failed to load data'

def test_T25(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert Add_stage(5) == 'Invalid input'