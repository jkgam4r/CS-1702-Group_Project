import json #import json module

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
    if type(stage_data) == list: #check that type is list
           
        if len(stage_data) == 3:  #check theres only 3 items
            
            valid_types = [str, int, str]
            
            for i in range (0, 2): #check each data value matches requirements
                if type(stage_data[i]) != valid_types[i]:
                    return 'invalid input'
                
            return 'valid input'
        
    return 'invalid input'

def view_stage(stage_name):
    if type(stage_name) != str or stage_name ==  '': #check input valid
        return 'invalid input'
    
    try:
        data = load_data('main/stage_data.json') #try load data
    except:
        return 'failed to load data'

    
    if type(data) != dict: #checks if data failed to load
        return data
    
    stage_ID = getID(stage_name)
    
    if stage_ID in data.keys(): #search for stage
        return data[stage_ID]
    else:
        return 'stage not found'    
    
def add_stage(stage_data):
    
    if Validate_Stage_Data(stage_data) == 'invalid input': #ensure valid data error
        return 'invalid input'
    
    stage_ID = getID(stage_data[0])
    
    data = load_data('main/stage_data.json')
    
    if type(data) != dict: #failed to load dict error check
        return 'load data error'
    
    if stage_ID in data.keys(): #name taken error
        return 'stage name taken'
    
    
    written = write_data('main/stage_data.json', stage_ID, stage_data) #write data to file
    
    if written == 'data written': #check whether data was written
        return "new stage added"
    else:   
        return "data write error"    

def delete_stage(stage_name):
    
    if type(stage_name) != str or stage_name == '': #check if input is valid
        return 'invalid input'
    
    stage_ID = getID(stage_name) #get the id of the stage
    
    data = load_data('main/stage_data.json') #load data
    
    if type(data) != dict: #check data loaded correctly
        return 'failed to load dict'
    
    if stage_ID not in data.keys(): #check if the stage is present
        return 'stage not found'
    
    del data[stage_ID] #delete stage
    
    try: #write new data to file
        with open('main/stage_data.json', 'w') as file:
            json.dump(data, file)
            
        return 'stage deleted'
    except:
        return 'failed to write to dict'
    
def update_stage(stage_data):
    if Validate_Stage_Data(stage_data) == 'invalid input': #ensure valid input
        return 'invalid input'
    
    stage_ID = getID(stage_data[0]) #get id for stage
    
    data = load_data('main/stage_data.json') #load data 
    
    if type(data) != dict: #check that data is loaded
        return 'failed to load dict'
    
    if stage_ID not in data.keys(): #ensure stage exists
        return 'stage not found'
    
    data[stage_ID][1] = stage_data[1] #overwrite existing data with new data
    data[stage_ID][2] = stage_data[2]
    
    try: #write new data to file
        with open('main/stage_data.json', 'w') as file:
            json.dump(data, file)
            
        return 'stage updated' #return error/sucess message
    except:
        return 'failed to write to dict'
    

def load_data(path):
    try:
        with open(path, 'r') as file:
            data = json.load(file) #open the file and load the data
        return data
    except:
        return "failed to load data" #error message if data load fails

def write_data(path, key, data): #write data to dict func, takes key and data - temporary function to establish JSON handling
    
    try:
        with open(path, 'r') as file:
            loaded_data = json.load(file) #open the file and load the data
    except:
        return "failed to load data" #error message if data fails to load

    loaded_data[key] = data

    try:
        with open(path, 'w') as file: #open file in write mode
            json.dump(loaded_data, file) #write over existing data with new data
        return 'data written'
    except:
        return 'data could not be written' #error message if data could be loaded but new data not written
