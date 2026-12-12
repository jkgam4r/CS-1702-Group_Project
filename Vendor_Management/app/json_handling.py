import json
import os

def json_to_dict(path): # importing the data from the json into the dictionary
    """
    Write from json file to python dict

    Parameters:
    path - string

    Returns:
    data - dictionary
    failed to read data - data not read
    """

    try:
        with open (path, "r") as file: # open file in read mode
            data = json.load(file) # read file into data
        return data # return data if successfully done
    except:
        return "failed to read data" # return error message
    

def dict_to_json(path, data): # saving any updated data back to the json
    """
    Write from python dict to json file
    
    Parameters:
    path - string
    data - dictionary

    Returns:
    data written - data written
    failed to write data - data not written
    """

    if not os.path.isfile(path): # if file doesnt exist
        return "failed to write data"

    try:
        with open (path, "w") as file: # open file in write mode
            json.dump(data, file) # overwrite old data with new data
        return "data written" # return message if successfully done
    except:
        return "failed to write data" # return error message