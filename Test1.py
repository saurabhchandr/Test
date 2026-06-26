# question 1 

def get_dict_value(dct, path):
    keys = path.split('.')
    current = dct

    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return None

    return current



sample = {"a": {"b": {"c": 42}}}
print(get_dict_value(sample, "a.b.c")) 
print(get_dict_value(sample, "a.b.d"))  



