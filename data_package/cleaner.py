def remove_duplicates(lst):
    return list(set(lst))

def strip_whitespaces(lst):
    new_list = []
    for i in lst:
        new_list.append(i.strip())
    return new_list