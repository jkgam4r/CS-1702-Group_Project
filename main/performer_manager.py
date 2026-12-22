def getID(performer_name):
    try:
        performerID = ''
        strings = performer_name.split()
        strings = strings.lower()
        for string in strings:
            performerID = performerID + string + '_'
        return performerID
    except:
        return None

def Validate_Performer_Data(performer_data):
    return

def view_performer(performer_name):
    return

def add_performer(performer_name):
    return

def delete_performer(performer_name):
    return

def update_performer(performer_name):
    return
