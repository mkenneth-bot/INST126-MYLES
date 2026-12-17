# %% [markdown]
# # Programming Exercise: Dictionaries

# %% [markdown]
# 
# ## Q1: Convert input values into a dictionary
# 
# Write a function called `create_dictionary` that takes 2 inputs --- my_key, my_value --- and returns a dictionary with value `my_value` corresponding with the key `my_key`.
# 
# Inputs:
# - `my_key` - key to put in dictionary
# - `my_value` - value to associate with key in dictionary
# 
# Returns:
# - `my_dictionary` 
# 
# For example, given 
# `my_key = 'a'`, `my_value = 4`
# as input arguments, your function should return `{'a': 4}`

# %%
# formulate your problem here

# %%
def create_dictionary(my_key, my_value):
    my_dictionary = {}
    my_dictionary[my_key] = my_value
    return my_dictionary

# %%
key_value = 'INST126 Professor'
value = "Mr. Erik Jones"
result = create_dictionary(key_value, value)

print(result)

# %%
# test your function here
newdict = create_dictionary('f', 4)

print(newdict)

# %%
# test your function again
dict2 = create_dictionary('strawberry', 10)

print(dict2)

# %%
# Run this cell to get feedback on your answer
def test_create_dictionary(answer):

    cases = [
        {"params": ('a','b'), "result": {'a':'b'}},
        {"params": (0,'b'), "result": {0:'b'}},
        {"params": (0,6), "result": {0:6}}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1,param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")

    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_create_dictionary(create_dictionary)

# %% [markdown]
# 
# ## Q2 BONUS: Create dictionary with keys and values lists
# 
# Write a function called `dict_from_lists()` that takes 2 inputs (`keys_list` and `values_list`) and returns a dictionary with keys from `keys_list` and values from `values_list`. The resulting dictionary should map each element from the key list with a value from the values list in the same index position (e.g., the first item in the key list should be associated with the first value, 2nd key with 2nd value, and so on)
# 
# Inputs
# - `keys_list` (`list`)
# - `values_list` (`list`)
# 
# Returns:
# - `dictionary` (`dict`)
# 
# given keys_list 
# 
# `['a', 'b']` and values_list `[4, 6]` 
# 
# as input arguments, 
# 
# `dict_from_lists` should return 
# 
# `{'a': 4, 'b': 6}` 
# 
# Your function should handle key/value lists of arbitrary length, but you can assume that both lists are of same size.

# %%
# formulate your problem here

# %%


# %%
# test your function here
keys_list = ['INST126 Professor', 'INST767 Professor', 'INFM737 Professor']
values_list = ['Dr. Joel Chan', 'Mr. Erik Jones', 'Dr. David Loshin']
dict_from_lists(keys_list, values_list)

# %%
# test your function with another list
keys_list = ['Green Planet', 'Closest Star', 'Star Birthplace']
values_list = ['Earth', 'Proxima Centauri', 'Nebula']
dict_from_lists(keys_list, values_list)

# %%
# Run this cell to get feedback on your answer
def test_dict_from_lists(answer):

    cases = [
        {"params": (['a','b'],['c','d']), "result": {'a':'c','b':'d'}},
        {"params": ([0,'b'],['c',1]), "result": {0:'c','b':1}},
        {"params": ([0,6,8,10],[5,1,2,3]), "result": {0:5,6:1,8:2,10:3}}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1,param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")

    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_dict_from_lists(dict_from_lists)

# %% [markdown]
# 
# ## Q3: Create an f-string with key and corresponding value from a dictionary
# 
# Write a function called `find_key_and_value()` that takes a dictionary and a key as input, and returns a message with the value corresponding to the entered `key`. 
# 
# Inputs:
# - `my_dictionary` (`dict`) - a dictionary with 2 or more key-value pairs
# - `my_key` - Key for which we want extract the corresponding value from the dictionary
# 
# Returns:
# - `message` - `The value {value} corresponds to the key {key}`
# 
# For example, given 
# 
# ```python
# dict1 = {
#     'laptop_brand': 'Apple',
#     'laptop_model': 'MacBook Air',
#     'laptop_os' : 'macOS',
#     'laptop_os_version': '10.15.7'
# }
# ```
#  
# 
# 
# `my_key = laptop_model` 
# 
# as input arguments, `find_key_and_value()` should return `The value MacBook Air corresponds to the key laptop_model`. 
#  
# NOTE: Pay special attention to the exact wording of the message in order to successfully pass the tests. You will probably find f-strings useful!

# %%
# formulate your problem here

# %%
def find_key_and_value(my_dictionary, my_key):
    value = my_dictionary[my_key]
    message = f"The value {value} corresponds to the key {my_key}"
    return message

# %%
# test your function here
laptop_dict = {
     'laptop_brand': 'Apple',
     'laptop_model': 'MacBook Air',
     'laptop_os' : 'macOS',
     'laptop_os_version': '10.15.7'
}
find_key_and_value(laptop_dict, 'laptop_model')

# %%
# test your function again
meal_dict = {
    'grain': 'Pasta',
    'protein': 'Chicken',
    'vegetable' : 'Broccoli',
    'sauce': 'Butter'
}
find_key_and_value(meal_dict, 'protein')

# %%
# Run this cell to get feedback on your answer
def test_find_key_and_value(answer):

    cases = [
        {"params": ({'smartphone_brand': 'Samsung', 'smartphone_model': 'S20'},"smartphone_brand"), "result": "The value Samsung corresponds to the key smartphone_brand"},
        {"params": ({'a': 'b', 'c': 'd'},"a"), "result": "The value b corresponds to the key a"},
        {"params": ({'p': 'q', 'r': 's'},"r"), "result": "The value s corresponds to the key r"}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1,param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")

    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_find_key_and_value(find_key_and_value)

# %% [markdown]
# ## Q4: Add a new key value pair to a dictionary
# 
# Write a function called `add_to_dict()` that takes a dictionary, a `key` and a `value` as input, and returns dictionary with the newly added key-value pair.
# 
# Inputs:
# - `dict1` (`dictionary`) 
# - `my_key` - A key
# - `my_value` - Value corresponding to the key 
# 
# Returns:
# - an updated version of the input dictionary with the new key-value pair
# 
# For example, given 
# ```python
# laptop_dict = {
#      'laptop_brand': 'Apple',
#      'laptop_model': 'MacBook Air'
# }
# ```
# 
# and
# 
# `my_key = 'laptop_os'` and `my_value = 'macOS'`
# 
# as input arguments, `add_to_dict()` should return 
#   
# ```python
# {
#     'laptop_brand': 'Apple',
#     'laptop_model': 'MacBook Air',
#     'laptop_os' : 'macOS'
# }
# ```

# %%
# formulate your problem here

# %%
def add_to_dict(dict1, my_key, my_value):
    dict1[my_key] = my_value
    return dict1

# %%
# test your function
laptop_dict2 = {
    'laptop_brand': 'Apple',
    'laptop_model': 'MacBook Air'
}

add_to_dict(laptop_dict2,'laptop_os', 'macOS')

# %%
# test your function again
meal_dict2 = {
    'grain': 'Pasta',
    'protein': 'Chicken'
}

add_to_dict(meal_dict2,'vegetable', 'Broccoli')

# %%
def test_add_to_dict(answer):

    cases = [
        {"params": ({'l':'m','n':'o'},'p','q'), "result": {'l':'m','n':'o','p':'q'}},
        {"params": ({'a': 'b','c': 'd'},'p','q'), "result": {'a': 'b','c': 'd','p': 'q'}},
        {"params": ({9: 'b','c': 'd'},66,'q'), "result": {9: 'b','c': 'd',66: 'q'}}
    ]

    failed_cases = []

    for case in cases:
        param1, param2, param3 = case['params']
        ref = case["result"]
        student_result = answer(param1,param2, param3)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2},{param3}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2},{param3}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_add_to_dict(add_to_dict)


# %% [markdown]
# ## Q5: Update a new value for a given key 
# 
# Write a function called `update_value_dict()` that takes a dictionary a `key` to be updated, and a new `value` to assign to the key as input, and returns the updated dictionary.
# 
# Inputs:
# -  Dictionary with 2 or more key-value pairs
# - `my_key` - Key whose value needs to be changed
# - `my_value` - New Value
# 
# Returns:
# - Updated Dictionary
# 
# For example, given 
# ```python
# my_dictionary = {
#      "INST201": "A-",
#      "INST126": "F",
#      "INST311": "B+"
# }
# ```
# and `'INST126'`,`'A'` as input arguments, `update_value_dict()` should return 
# ```python
# dict2 = {
#      "INST201": "A-",
#      "INST126": "A",
#      "INST311": "B+"
# }
# ```

# %%
# formulate your problem here

# %%
def update_value_dict(my_dictionary, my_key, my_value):
    my_dictionary[my_key] = my_value
    return my_dictionary

# %%
# test your function here
classes = {
     "INST201": "A-",
     "INST126": "F",
     "INST311": "B+"
 }

update_value_dict(classes, 'INST126', 'A')

# %%
# test with another dictionary (or more)!
another_dictionary = {
    'Joel': 83,
    'Sarah': 95,
    'RK': 96,
    'Samar': 92
}
# can you update it so Sarah is now scoring 100?
update_value_dict(another_dictionary, 'Sarah', 100)

# %%
def test_update_value_dict(answer):
    cases = [
        {"params": ({'a': 'b','c': 'd'},'a','hi'), "result": {'a': 'hi','c': 'd'}},
        {"params": ({'a': 'b','c': 'd'},'c','hello'), "result": {'a': 'b','c': 'hello'}},
        {"params": ({'a': 'b','c': 'd'},'a',2), "result": {'a': 2,'c': 'd'}}
    ]

    failed_cases = []

    for case in cases:
        param1, param2, param3 = case['params']
        ref = case["result"]
        student_result = answer(param1,param2,param3)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2},{param3}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2},{param3}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_update_value_dict(update_value_dict)

# %% [markdown]
# ## Q6 BONUS: Find out the number of keys in a dictionary
# 
# Write a function called `count_keys()` that takes a `dict` as input, and returns the number of keys as output.
# 
# Inputs:
# - Dictionary with 2 or more key-value pairs
# 
# Returns:
# - `number_of_keys` - number of keys in the input dictionary
# 
# For example, given 
# ```python
# dict1 = {
#      "INST201": "A-",
#      "INST126": "F",
#      "INST311": "B+"
# }
# ``` 
# as input argument, `count_keys()` should return `3` 

# %%
# formulate your problem here

# %%


# %%
# test your function here
classes2 = {
     "INST201": "A-",
     "INST126": "A",
     "INST311": "B+",
     "INST326": "A-"
 }
count_keys(classes2)

# %%
# test your function again
meal_dict = {
    'grain': 'Pasta',
    'protein': 'Chicken',
    'vegetable' : 'Broccoli',
    'sauce': 'Butter'
}
count_keys(meal_dict)

# %%
def test_count_keys(answer):

    cases = [
        {"params": ({'a': 'b','c': 'd'}), "result": 2},
        {"params": ({'a': 'b','c': 'd','e':'f'}), "result": 3},
        {"params": ({'a': 'b'}), "result": 1}
    ]

    failed_cases = []

    for case in cases:
        param1 = case['params']
        ref = case["result"]
        student_result = answer(param1)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_count_keys(count_keys)


# %% [markdown]
# ## Q7: Display keys or values of a dictionary as a list
# 
# Write a function called `list_keys_or_values()` that takes two arguments. The first is a dictionary. The second is a string that can be either `"keys"` or `"values"`. If `"keys"` is the string, the function should return all keys in the dictionary as a list. If `"values"` is the string, the function should return all values in the dictionary as a list.
# 
# Inputs:
# - Dictionary with 2 or more key-value pairs
# - A string that specifies whether we want to return the dictionary keys (string should be exactly `"keys"`) or values (argument should be exactly `"values"`). If the string is not `"keys"` or `"values"`, return a string `'Invalid Choice: <user's choice>'`.
# 
# 
# *NOTE: if your function uses different arguments than keys or values for the string, the test will fail even if your logic is correct!*
# 
# Returns:
# - List of either keys or values
# 
# For example, given 
# ```python
# dict1 = {
#     'grain': 'Pasta',
#     'protein': 'Chicken',
#     'vegetable' : 'Broccoli',
#     'sauce': 'Butter'
# }
# ```
# 
# * The function call `list_keys_or_values(dict1, "keys")` should return `['grain', 'protein', 'vegetable', 'sauce']` as output.
# * The function call `list_keys_or_values(dict1, "values")` should return `['Pasta', 'Chicken', 'Broccoli', 'Butter']` as output.
# * The function call `list_keys_or_values(dict1, "blah")` should return `"Invalid Choice: blah"` as output.

# %%
# formulate your problem here

# %%
def list_keys_or_values(my_dict, request):
    if request == "keys":
        return my_dict.keys()
    elif request == "values":
        return my_dict.values()
    else:
        return f"Invalid Choice: {request}"

# %%
# test your function here
meal_dict = {
    'grain': 'Pasta',
    'protein': 'Chicken',
    'vegetable' : 'Broccoli',
    'sauce': 'Butter'
}
keys = list_keys_or_values(meal_dict, 'keys')
print(keys)

# %%
# and here
values = list_keys_or_values(meal_dict, 'values')
print(values)

# %%
from collections.abc import KeysView, ValuesView

def test_list_keys_or_values(answer):

    cases = [
        {"params": ({ 'smartphone_brand': 'Samsung', 'smartphone_model': 'S20', 'smartphone_os' : 'Android', 'smartphone_os_version': '10.2.2' },'keys'), "result": ['smartphone_brand', 'smartphone_model', 'smartphone_os', 'smartphone_os_version']},
        {"params": ({ 'smartphone_brand': 'Samsung', 'smartphone_model': 'S20', 'smartphone_os' : 'Android', 'smartphone_os_version': '10.2.2' },'values'), "result": ['Samsung', 'S20', 'Android', '10.2.2']},
        {"params": ({'a': 'b'},'keys'), "result": ['a']},
        {"params": ({'a': 'b'},'blah'), "result": "Invalid Choice: blah"}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1, param2)
        if isinstance(student_result, KeysView) or isinstance(student_result, ValuesView):
            student_result = list(student_result)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_list_keys_or_values(list_keys_or_values)


# %% [markdown]
# ## Q8: Check if something is a key in a dictionary
# 
# Write a function called `find_key()` that takes a dictionary and a string as input, and returns `True` or `False` based on whether the key is present in the dictionary or not.
# 
# Inputs:
# - Dictionary with 2 or more key-value pairs
# - A key which we want to check if is present in the dictionary.
# 
# Returns:
# - `True` or `False` based on whether key is present or not
# 
# For example, given 
# ```python
# dict1 = {
#     'grain': 'Pasta',
#     'protein': 'Chicken',
#     'vegetable' : 'Broccoli',
#     'sauce': 'Butter'
# }
# ``` 
# 
# the function call `find_key(dict1, "grain")` should return `True` (Boolean) as output, because the dictionary contains the key/value pair `grain: 'Pasta'`.

# %%
# formulate your problem here

# %%
def find_key(my_dictionary, my_key):
    if my_key in my_dictionary:
        return True
    else:
        return False

# %%
# test your function
meal_dict = {
   'grain': 'Pasta',
    'protein': 'Chicken',
    'vegetable' : 'Broccoli',
    'sauce': 'Butter'
}

find_key(meal_dict, 'grain')

# %%
# another test
find_key(meal_dict, 'dairy')

# %%
def test_find_key(answer):

    cases = [
        {"params": ({'smartphone_brand': 'Apple'},'smartphone_brand'), "result": True},
        {"params": ({'smartphone_brand': 'Apple'},'no'), "result": False},
        {"params": ({'a': 'b',0:'d'},0), "result": True}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1, param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_find_key(find_key)


# %% [markdown]
# ## Q9: Update values of matched keys from another dictionary
# 
# Write a function called `update_dict_values()` that takes a base dictionary and a value updates dictionary, --- which contains keys to be updated with their new value --- as input, and returns an updated base_dictionary with corresponding keys updated.
# 
# Inputs:
# - Base Dictionary - Dictionary with 2 or more key-value pairs
# - Value Updates Dictionary - Dictionary with values which we want to be updated in the base dictionary
# 
# Returns:
# - Updated Dictionary
# 
# For example, given 
# ```python
# base_dict = {
#      "INST201": "A-",
#      "INST126": "F",
#      "INST311": "B+"
# }
# ``` 
# and
# 
# ```python
# values_updates = {
#      "INST126": "C+",
#      "INST311": "A-"
# }
# ``` 
#  
# as input arguments, `update_dict_values()` should return 
# ```python
# updated_dict = {
#      "INST201": "A-",
#      "INST126": "C+",
#      "INST311": "A-"
# }
# ``` 

# %%
# formulate your problem here

# %%
def update_dict_values(my_dictionary, update):
    for key, value in update.items():
        my_dictionary[key] = value
    return my_dictionary

# %%
base_dictionary = {
     "INST201": "A-",
     "INST126": "F",
     "INST311": "B+"
 }
dict_updates = {
     "INST126": "C+",
     "INST311": "A-"
 }
updated_dict = update_dict_values(base_dictionary, dict_updates)
updated_dict

# %%
def test_update_dict_values(answer):

    cases = [
        {"params": ({'name': 'Erik', "age": 22, 'occupation': "student"},
                    {"age": 28, 'occupation': "engineer"}), 
        "result": {'name': 'Erik', "age": 28, 'occupation': "engineer"}},
        {"params": ({'item': 'iPhone', "brand": "Apple", 'cost': 300.00},
                    {"item": "iPhone Pro", 'cost': 600.00}), 
        "result": {"item": "iPhone Pro", "brand": "Apple", 'cost': 600.00}},
        {"params": ({'pocket': 'empty', "backpack": "full", 'briefcase': "empty"},
                    {"pocket": "full", 'backpack': "empty"}), 
        "result": {'pocket': 'full', "backpack": "empty", 'briefcase': "empty"}}
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1, param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_update_dict_values(update_dict_values)


# %% [markdown]
# 
# ## Q10 BONUS: Convert a list of strings into a dictionary
# 
# Write a function called `list_to_dict()` that takes in a `input_list` which contains strings composed of a key and value, separated by a `separator`, and returns a `dictionary` representation of that list of strings, mapping each key to its corresponding value. 
# 
# Inputs:
# - `input_list` (`list`) - list of strings, where each string is composed of a key and value, separated by a separator
# - `separator` (`str`) - the character/string that separates the key and value portions of the strings in the input list
# 
# Returns:
# - `result_dict` (`dictionary`) - dictionary representation of the input list that maps each key with its corresponding value
# 
# For example, given 
# ```python
# input_list = [
#      "stephen curry,warriors",
#      "lebron james,lakers",
#      "kevin durant,nets",
#      "giannis antetokounmpo,bucks"
# ]
# ``` 
#  and 
# `separator = ","` 
#  
# as input arguments, `list_to_dict()` should return
# ```python
# result_dict = {
#      "stephen curry": "warriors",
#      "lebron james": "lakers",
#      "kevin durant": "nets",
#      "giannis antetokounmpo": "bucks"
# }
# ``` 
# 
# Notice how it breaks up the strings based on the comma, and then creates key/value pairs for each split string.

# %%
# formulate your problem here

# %%


# %%
input_list = [
     "stephen curry,warriors",
     "lebron james,lakers",
     "kevin durant,nets",
     "giannis antetokounmpo,bucks"
]
separator = ","
result = list_to_dict(input_list, separator)
print(result)

# %%
def test_list_to_dict(answer):

    cases = [
        {"params": (["lunch,bread","breakfast,cereal","dinner,spaghetti"],","), 
         "result": {"lunch": "bread", "breakfast": "cereal", "dinner": "spaghetti"}},
        {"params": (["bread-$2.50","cereal-$1.25","spaghetti-$5.00"],"-"), 
         "result": {"bread": "$2.50", "cereal": "$1.25", "spaghetti": "$5.00"}},
        {"params": (["INST126,undergraduate","INST326,undergraduate","INST802,graduate"],","), 
         "result": {"INST126": "undergraduate", "INST326": "undergraduate", "INST802": "graduate"}}   
    ]

    failed_cases = []

    for case in cases:
        param1, param2 = case['params']
        ref = case["result"]
        student_result = answer(param1, param2)
        if student_result != ref:
            fail_msg = f"ERROR: Got {student_result} instead of {ref} for input {param1},{param2}."
            print(fail_msg)
            failed_cases.append(fail_msg)
        else:
            print(f"SUCCESS: Got {student_result} for input {param1},{param2}.")
    
    if len(failed_cases) == 0:
        print("\nCongrats, your function works for all test cases!")
    else:
        print("\nSomething's not quite right: : modify your function so that it can pass all the test cases. Pay extra attention to the ERROR cases above.")

test_list_to_dict(list_to_dict)



