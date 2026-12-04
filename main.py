from deck import Deck
from player import Player

player = Player("Player")

while True:
    deck = Deck()
    deck.shuffle()
    player.score = 0

    first_card = deck.draw_card()
    print("First card:", first_card)

    while True:
        if len(deck.cards) == 0:
            print("You survived the deck :)!")
            break

        guess = input("Higher or lower? (h/higher or l/lower: ")

        if guess != "h" and guess != "l" and guess != "higher" and guess != "lower":
            print("Invalid input! Choose h/higher or l/lower.")
            continue

        next_card = deck.draw_card()
        print("Next card:", next_card)

        if next_card.value == first_card.value:
            player.add_points(1)
            print("Equal card! +1 point")

        elif (guess == "h" or guess == "higher") and next_card.value > first_card.value:
            player.add_points(3)
            print("Correct! +3 points")

        elif (guess == "l" or guess == "lower") and next_card.value < first_card.value:
            player.add_points(3)
            print("Correct! +3 points")

        else:
            print("Wrong!")
            break

        print("Score:", player.score)
        first_card = next_card

    print("Final score:", player.score)
    again = input("Play again? (Yes/No): ")
    if again != "Yes":
        print("Thanks for playing!")
        break