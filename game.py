"""
"""

import random

def draw_two_players(players: list) -> tuple[dict, dict] :
    """
    """

    left = random.choice(players)
    right = random.choice(players)

    while right["name"] == left["name"]:
        right = random.choice(players)

    return left, right

def is_answer_correct(answer: str, left_goals: int, right_goals: int) -> bool:
    """
    """

    if right_goals >= left_goals and answer == "+":
        return True
    
    elif right_goals < left_goals and answer == '-':
        return True
    
    else:
        return False


if __name__ == "__main__":
    import data
    metric, players = data.charge_players()
    left, right = draw_two_players(players)
    print(left,right)




