import json

def load_data(path):
    try:
        with open (path, 'r') as file:
            data = json.load(file)
        return data
    except Exception as e:
        print(e)
        return "failed to load data"
    
def write_data(path, key, data):
    try:
        with open (path, 'r') as file:
            loaded_data = json.load(file)
    except:
        return "failed to load data"
    
    loaded_data[key] = data
    
    try:
        with open (path, 'w') as file:
            json.dump(loaded_data, file)
        return 'data written'
    except:
        return 'data could not be written'


def getID(performer_name):
    try:
        if performer_name == '':
            return None
        performerID = ''
        strings = performer_name.lower().split()
        for string in strings:
            performerID = performerID + string + '_'
        return performerID[:-1]
    except:
        return None

def Validate_Performer_Data(performer_data):
    if type(performer_data) == list:
        if len(performer_data) == 3:
            valid_types = [str, str, str]
            for i in range (0, 2):
                if type(performer_data[i]) != valid_types[i]:
                    return 'invalid input'
                
            return 'valid input'
    return 'invalid input'

def view_performer(performer_name):
    if type(performer_name) != str or performer_name == '':
        return 'invalid input'
    
    data = load_data('main/performer_data.json')
    if data == 'failed to load data':
        return 'failed to load data'
    
    
    performer_ID = getID(performer_name)
    
    if performer_ID in data.keys():
        return data[performer_ID]
    else:
        return 'performer not found'
    


def add_performer(performer_data):
    if Validate_Performer_Data(performer_data) == 'invalid input':
        return 'invalid input'
    
    performer_ID = getID(performer_data[0])
    
    data = load_data('main/performer_data.json')
    
    if type(data) != dict:
        return 'load data error'
    
    if performer_ID in data.keys():
        return 'performer name taken'
    
    written = write_data('main/performer_data.json', performer_ID, performer_data)
    
    if written == 'data written':
        return 'new performer added'
    else:
        return 'data write error'

def delete_performer(performer_name):
    
    if type(performer_name) != str or performer_name == '':
        return 'invalid input'
    
    performer_ID = getID(performer_name)
    
    data = load_data('main/performer_data.json')
    
    if type(data) != dict:
        return 'failed to load error'
    
    if performer_ID not in data.keys():
        return 'performer not found'
    
    del data[performer_ID]
    
    try:
        with open('main/performer_data.json', 'w') as file:
            json.dump(data, file)
        return 'performer deleted'
    except:
        return 'failed to write to dict'

def update_performer(performer_data):
    if Validate_Performer_Data(performer_data) == 'invalid input':
        return 'invalid input'
    
    performer_ID = getID(performer_data[0])
    
    data = load_data('main/performer_data.json')
    
    if type(data) != dict:
        return 'failed to load error'
    
    if performer_ID not in data.keys():
        return 'performer not found'
    
    data[performer_ID][1] = performer_data[1]
    data[performer_ID][2] = performer_data[2]
    
    try:
        with open('main/performer_data.json', 'w') as file:
            json.dump(data, file)
            
        return 'performer updated'
    except:
        return 'failed to write to dict'

