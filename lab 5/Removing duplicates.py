def remove_duplicates(items):
    result = []
    for x in items:
        if x not in result:
            result.append(x)
    return result

print(remove_duplicates([10, 20, 10, 30, 20, 40, 30, 50]))