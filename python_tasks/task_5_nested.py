# Task: Deep Dictionary Navigation
# Instructions: Extract 'year'. If any key is missing, return "Unknown".

def get_vehicle_year(data):
    # TODO: Write your logic here safely
    counter = 0
    temp_map = data
    
    while counter < 3: 
        if counter == 0: 
            if 'specs' in temp_map:
                temp_map = temp_map['specs']
                counter += 1
            else: 
                break
        elif counter == 1: 
            if 'model_info' in temp_map: 
                temp_map = temp_map['model_info']
                counter += 1
            else:
                break
        else: 
            if 'year' in temp_map: 
                return temp_map['year']
    
    return "Unknown"

# Test Case
vehicle = {'specs': {'model_info': {'year': 2024}}}
ss = {'specs': {'hi': {'year': 2024}}}
# Expected: 2024
print(get_vehicle_year(vehicle))