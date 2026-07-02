def get_dict_value(dct, path):
    keys = path.split(".")

    for key in keys:
        if key in dct:
            dct = dct[key]
        else:
            return None

    return dct


sample = {"a": {"b": {"c": 42}}}

print(get_dict_value(sample, "a.b.c"))
print(get_dict_value(sample, "a.b.d"))
