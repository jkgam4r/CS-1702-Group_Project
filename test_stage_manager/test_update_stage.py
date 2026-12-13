from main.stage_manager import update_stage

def setup_file(tmp_path, monkeypatch):
    file = tmp_path / "Stage_Data.json"
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T36(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 1', 500, 'Liverpool']) == 'Stage updated'

def test_T37(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 2', 2000, 'London']) == 'Stage updated'

def test_T38(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 4', 500, 'Liverpool']) == 'Stage not found'

def test_T39(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(51234) == 'Invalid input'

def test_T40(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage([]) == 'Invalid input'

def test_T41(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 1', 500]) == 'Invalid input'

def test_T42(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_stage(['stage 1', 500, 'Liverpool']) == 'Failed to load dict'

def test_T43(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_stage(5) == 'Invalid input'