"""
"""

def show_duel(left: dict, right: dict, metric: str) -> None:
    """
    """

    print(f"LEFT: {left['name']} -> {left[metric]} goals")
    print(f"RIGHT: {right['name']} -> ???? goals")

def ask_plus_or_minus(right: dict) -> str:
    """
    """

    answer = input(f"Does {right['name']} have MORE (+) or LESS (-) goals? ")
    return answer

def show_result(right: dict, metric: str, correct: bool) -> None:

    print(f"-> {right['name']} had {right[metric]} goals")

    if correct:
        print("WON!")

    else:
        print("LOST!")