def my_string_index(str1, char1): 
    for index in range(len(str1)):
        if str1[index] == char1:
            return index
    return -1

# print(my_string_index("hello","l"))
# print(my_string_index("aaaaa","b"))