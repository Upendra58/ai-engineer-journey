"""Bob, a lackadaisical teenager, replies to whatever you say."""


def response(hey_bob):
    """Return Bob's reply to the given sentence."""
    sentence = hey_bob.strip()

    if not sentence:
        return "Fine. Be that way!"

    is_question = sentence.endswith("?")
    is_yelling = sentence.isupper()

    if is_yelling and is_question:
        return "Calm down, I know what I'm doing!"
    if is_yelling:
        return "Whoa, chill out!"
    if is_question:
        return "Sure."
    return "Whatever."