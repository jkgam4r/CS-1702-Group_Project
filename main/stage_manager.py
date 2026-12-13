def getID(stage_name):
    try:
        if stage_name == '': #check if empty string
            return None
        
        stageID = ''
        strings = stage_name.split() #break name into strings
        
        for string in strings: #loop through each string adding underscores
            stageID = stageID + string + '_'
        stageID = stageID[:-1]
        
        return stageID
    
    except:
        return None
    

def Validate_Stage_Data(stage_data):
    
    if type(stage_data) == list:
        
        if len(stage_data) == 3:
            
            valid_types = [str, int, str]
            for i in range (0, 2):
                if type(stage_data[i]) == valid_types[i]:
                    return 'Valid Input'
                
    return 'Invalid Input'
        

def view_stage(stage_name):
    return

def add_stage(stage_data):
    return

def delete_stage(stage_name):
    return

def update_stage(stage_data):
    return