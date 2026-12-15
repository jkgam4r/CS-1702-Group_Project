from app.json_handling import json_to_dict, dict_to_json
json_path = "app/vendor_data.json"
vendor_data = {}

def add_vendor(name, food_type, location):
    """
    Add a new vendor to the vendor_data.json file

    Parameters:
    name - string
    food_type - string
    location - string

    Returns:
    "invalid data" - string
    "vendor name cannot be blank" - string
    "vendor name taken" - string
    "error in loading vendor data from file" - string
    "vendor added" - string
    "error in writing vendor data to file" - string
    "unknown error in writing data to file" - string
    """

    # invalid types
    if type(name) != str:
        return "invalid data"
    if type(food_type) != str:
        return "invalid data"
    if type(location) != str:
        return "invalid data"

    # name blank
    if name == "":
        return "vendor name cannot be blank"

    # name already taken
    name_taken = view_vendor(name)
    if type(name_taken) == list: # no error received from view_vendor
        return "vendor name taken" # return error message

    # name is usable, add vendor to dictionary
    vendor_data = json_to_dict(json_path) # import all vendors from file
    if type(vendor_data) != dict:
        return "error in loading vendor data from file"
    
    # no reading error occured
    vendor_data[name] = [name, food_type, location]
    write_result = dict_to_json(json_path, vendor_data) # write data back to file

    if write_result == "data written": # written successfully
        return "vendor added"
    elif write_result == "failed to write data": # failed to write error
        return "error in writing vendor data to file"
    else: 
        return "unknown error in writing data to file"



def view_vendor(name):
    """
    View vendor data from file

    Parameters:
    name - string

    Returns:
    "invalid data" - string
    "error in loading vendor data from file" - string
    "vendor not found in dictionary" - string
    [name, food type, location] - list
    """
    if type(name) != str:
        return "invalid data" # return error message
    if name == "":
        return "invalid data"

    vendor_data = json_to_dict(json_path) # import all vendors from file
    if type(vendor_data) != dict:
        return "error in loading vendor data from file" # return error message

    try:
        viewing_vendor: list = vendor_data[name]
    except KeyError: # name not found in dictionary
        return "vendor not found in dictionary" # return error message
    else: # name was found in dictionary
        return viewing_vendor # return data



def update_vendor(name, new_food_type, new_location):
    """
    Update vendor data from file

    Parameters:
    name - string
    new_food_type - string
    new_location - string

    Returns:
    “invalid data” - string
    "vendor cannot be updated as it doesnt exist" - string
    "error in loading vendor data from file" - string
    "vendor updated" - string
    "error in writing vendor data to file" - string
    "unknown error in writing data to file" - string
    error message from view_vendor - string

    Note:
    Vendor name cannot be updated, due to key issues
    """
    # invalid types
    if type(name) != str:
        return "invalid data"
    if type(new_food_type) != str:
        return "invalid data"
    if type(new_location) != str:
        return "invalid data"
    if name == "":
        return "invalid data"
    if new_food_type == "":
        return "invalid data"
    if new_location == "":
        return "invalid data"

    # if vendor exists
    vendor_exists = view_vendor(name)
    if vendor_exists == "vendor not found in dictionary": # vendor not found
        return "vendor cannot be updated as it doesnt exist"

    # vendor does exist
    all_vendor_data = json_to_dict(json_path) # import all vendors from file
    if type(vendor_data) != dict:
        return "error in loading vendor data from file" # return error message

    # data loaded correctly
    if type(vendor_exists) != list:
        return vendor_exists
    vendor_exists[1] = new_food_type # overwrite food type
    vendor_exists[2] = new_location # overwrite location
    # now the list old_data should be [name, NEW food type, NEW location] bc cant update names, this is why i had to add this bit and change all the parameters slightly

    all_vendor_data.update({name: vendor_exists}) # update vendor
    write_result = dict_to_json(json_path, all_vendor_data) # write data back to file

    if write_result == "data written": # written successfully
        return "vendor updated"
    elif write_result == "failed to write data": # failed to write error
        return "error in writing vendor data to file"
    else: # completely unknown error
        return "unknown error in writing data to file"



def delete_vendor(name):
    """
    Delete vendor data from file

    Parameters:
    name - string

    Returns:
    "invalid data" - string
    "vendor cannot be updated as it doesnt exist" - string
    "error in loading vendor data from file" - string
    "vendor deleted" - string
    "error in writing vendor data to file" - string
    "unknown error in writing data to file" - string
    error message from view_vendor - string
    """

    # invalid type
    if type(name) != str:
        return "invalid data"
    if name == "":
        return "invalid data"

    # if vendor exists
    vendor_exists = view_vendor(name) # use index 0 to access the true or false part
    if vendor_exists == "vendor not found in dictionary": # vendor not found
        return "vendor cannot be updated as it doesnt exist"
    elif type(vendor_exists) != list:
        return vendor_exists

    # vendor does exist
    # load data from file
    vendor_data = json_to_dict(json_path) # import all vendors from file
    try:
        vendor_data = dict(vendor_data)
    except TypeError: # failed to read data error
        return "error in loading vendor data from file"

    # remove vendor from dict
    vendor_data.pop(name)

    # store data back in file
    write_result = dict_to_json(json_path, vendor_data) # write data back to file

    if write_result == "data written": # written successfully
        return "vendor deleted"
    elif write_result == "failed to write data": # failed to write error
        return "error in writing vendor data to file"
    else: # completely unknown error
        return "unknown error in writing data to file"