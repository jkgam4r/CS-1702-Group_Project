import json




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
    return

def add_performer(performer_name):
    return

def delete_performer(performer_name):
    return

def update_performer(performer_name):
    return
