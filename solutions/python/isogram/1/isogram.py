def is_isogram(phrase):
    word = phrase.lower()
    letters =[]
    for words in word:
        if words.isalpha():
            if words in letters:
                return False
            letters.append(words)
    return True
