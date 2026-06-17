"""
"""

import json

def charge_players(path="players.json"):
    """
    """
    try:

        with open(path, encoding="utf-8") as f:
            data = json.load(f)

        return data["metric"], data["players"]
    
    except FileNotFoundError:
        print(f"File not found: {path}")
        return None,None
    
    except json.JSONDecodeError:
        print(f"json decode error: {path}")
        return None,None


if __name__ == "__main__":
    metric, players = charge_players()
    print(metric)
    print(players)