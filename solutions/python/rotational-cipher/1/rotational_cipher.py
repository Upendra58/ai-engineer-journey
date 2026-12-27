def rotate(text, key):
    result = ""
    for char in text:
        if not char.isalpha():
            result += char
            continue
        if char.isupper():
            base = ord('A')
        else:
            base = ord('a')
        # find alphabet index:
        a_index = ord(char)-base
        # new_index
        n_index = (a_index+key)% 26
        # convert back to character
        n_char = chr(base+n_index)
        result += n_char

    return result
        
