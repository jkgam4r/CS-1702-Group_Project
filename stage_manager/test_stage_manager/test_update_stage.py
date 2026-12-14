from main.stage_manager import update_stage

def setup_file(tmp_path, monkeypatch):
    folder = tmp_path / 'main'
    folder.mkdir()
    file = folder / "Stage_Data.json"
    file.write_text('{"stage_1": ["stage 1", 100, "L"], "stage_2": ["stage 2", 1000, "manchester"]}')
    monkeypatch.chdir(tmp_path)

def test_T36(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 1', 500, 'Liverpool']) == 'stage updated'

def test_T37(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 2', 2000, 'London']) == 'stage updated'

def test_T38(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 4', 500, 'Liverpool']) == 'stage not found'

def test_T39(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(51234) == 'invalid input'

def test_T40(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage([]) == 'invalid input'

def test_T41(tmp_path, monkeypatch):
    setup_file(tmp_path, monkeypatch)
    assert update_stage(['stage 1', 500]) == 'invalid input'

def test_T42(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_stage(['stage 1', 500, 'Liverpool']) == 'failed to load dict'

def test_T43(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert update_stage(5) == 'invalid input'