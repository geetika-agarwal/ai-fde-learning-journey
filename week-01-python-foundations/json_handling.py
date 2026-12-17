import json

# JSON to Python
json_string = '{"name": "John", "age": 30, "city": "New York"}'
python_dict = json.loads(json_string)
print(python_dict)  # Output: {'name': 'John', 'age': 30, 'city': 'New York'}

# Python to JSON
python_dict = {"name": "John", "age": 30, "city": "New York"}
json_string = json.dumps(python_dict)
print(json_string)  # Output: {"name": "John", "age": 30, "city": "New York"}

'''
    We can the following python objects into JSON strings:
    - dict -> JSON object
    - list -> JSON array
    - tuple -> JSON array
    - string -> JSON string
    - int -> JSON number
    - float -> JSON number
    - True -> JSON true
    - False -> JSON false
    - None -> JSON null
'''

# Format the results
formatted_json = json.dumps(python_dict, indent=4, separators=(". ", " = "))

# Order the results
ordered_json = json.dumps(python_dict, sort_keys=True)

# Using json.dump() and json.load() to write and read JSON data from a file

# Writing JSON data to a file
with open("data.json", "w") as json_file:
    json.dump(python_dict, json_file)

# Reading JSON data from a file
with open("data.json", "r") as json_file:
    data = json.load(json_file)
    print(data)  # Output: {'name': 'John', 'age': 30, 'city': 'New York'}