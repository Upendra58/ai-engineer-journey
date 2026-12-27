"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers.

    Parameters:
        number (int): The current round number.

    Returns:
        list: The current round number and the two that follow.
    """
    list = [number,number+1, number+2]
    return list
    


def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers.

    Parameters:
        rounds_1 (list): The first rounds played.
        rounds_2 (list): The second group of rounds played.

    Returns:
        list:  All rounds played.
    """
    list = rounds_1 + rounds_2
    return list
    
    


def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number.

    Parameters:
        rounds (list): The rounds played.
        number (int): The round number.

    Returns:
        bool: Was the round played?
    """
    for round_table in rounds:
        if number == round_table:
            return True
    return False


def card_average(hand):
    """Calculate and returns the average card value from the list.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        float: The average value of the cards in the hand.
    """
    average  = sum(hand)/ len(hand)
    return average


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Does one of the approximate averages equal the `true average`?
    """
    first_last_average = (hand[0]+hand[len(hand)-1])/2
    middle_card = hand[len(hand)//2]
    true_average = card_average(hand)
    if first_last_average  == true_average:
        return True
    elif middle_card == true_average:
        return True
    else:
        return False

def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values).

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        bool: Are the even and odd averages equal?
    """
    even_cards = []
    odd_cards = []

    for index, value in enumerate(hand):
        if index % 2 == 0:
            even_cards.append(value)
        else:
            odd_cards.append(value)

    if len(even_cards) == 0 or len(odd_cards) == 0:
        return False

    even_avg = sum(even_cards) / len(even_cards)
    odd_avg = sum(odd_cards) / len(odd_cards)

    return even_avg == odd_avg
    


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2.

    Parameters:
        hand (list): The cards in the hand.

    Returns:
        list: The hand with Jacks (if present) value doubled.
    """
    if hand[len(hand)-1] == 11:
        final_value = 2 * hand[len(hand)-1]
        hand[len(hand)-1] = final_value
    return hand
        
        
