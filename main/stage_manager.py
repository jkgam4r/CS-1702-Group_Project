def getID(stage_name):
    try:
        stageID = ''
        strings = stage_name.split()
        for string in strings:
            stageID = stageID + string + '_'
        return stageID
    except:
        return None

def Validate_Stage_Data(stage_data):
    return

def view_stage(stage_name):
    return

def add_stage(stage_data):
    return

def delete_stage(stage_name):
    return

def update_stage(stage_data):
    return