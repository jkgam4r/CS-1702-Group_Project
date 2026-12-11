from main.stage_manager import view_stage

def test_T14():
    assert view_stage('stage 1') == ['stage 1', 100, 'L']

def test_T15():
    assert view_stage('stage 2') == ['stage 2', 1000, 'manchester']

def test_T16():
    assert view_stage('stage 4') == 'Stage not found'

def test_T17():
    assert view_stage(51234) == 'Invalid input'

def test_T18():
    assert view_stage('') == 'Invalid input'

def test_T19(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert view_stage('Stage 1') == 'Failed to load data'

def test_T20(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert view_stage(5) == 'Invalid input'