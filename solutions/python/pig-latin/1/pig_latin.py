"""Translate English text to Pig Latin."""


def translate(text):
    """Return the Pig Latin translation of the given text."""
    vowels = "aeiou"
    result = []

    for word in text.split():
        # Rule 1: starts with a vowel, "xr" or "yt"
        if word[0] in vowels or word.startswith(("xr", "yt")):
            result.append(word + "ay")
            continue

        for index, letter in enumerate(word):
            # Rule 3: consonants (if any) followed by "qu"
            if word[index:index + 2] == "qu":
                split = index + 2
                result.append(word[split:] + word[:split] + "ay")
                break

            # Rules 2 and 4: first vowel, or a "y" that is not the first letter
            if letter in vowels or (letter == "y" and index > 0):
                result.append(word[index:] + word[:index] + "ay")
                break
        else:
            # No vowel found at all, so just add "ay"
            result.append(word + "ay")

    return " ".join(result)