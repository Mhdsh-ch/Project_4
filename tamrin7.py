def mystrip(text):
    end_index = len(text)
    for j in range(len(text) - 1, -1, -1):
        if text[j] != ' ':
            end_index = j + 1
            break
    
    return text[:end_index]

user_input = input("inter string : ")
stripped_result = mystrip(user_input)
print(f"'{stripped_result}'")