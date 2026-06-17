import data
import game
import ui

def main():

    metric, players = data.charge_players()

    left, right = game.draw_two_players(players)

    ui.show_duel(left, right, metric)

    answer = ui.ask_plus_or_minus(right)

    correct = game.is_answer_correct(answer, left[metric], right[metric])

    ui.show_result(right, metric, correct)

if __name__ == "__main__":
    main()