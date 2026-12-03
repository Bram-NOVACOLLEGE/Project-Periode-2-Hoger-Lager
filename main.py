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

        guess = input("Higher or lower? (h/l):")

        if guess != "h" and guess != "l":
            print("Invalid input! Choose h or l.")
            continue

        next_card = deck.draw_card()
        print("Next card:", next_card)

        if next_card.value == first_card.value:
            player.add_points(1)
            print("Equal card! +1 point")

        elif guess == "h" and next_card.value > first_card.value:
            player.add_points(3)
            print("Correct! +3 points")

        elif guess == "l" and next_card.value < first_card.value:
            player.add_points(3)
            print("Correct! +3 points")

        else:
            print("Wrong!")
            break

        print("Score:", player.score)
        first_card = next_card

    print("Final score:", player.score)
    again = input("Play again? (yes/no): ")
    if again != "yes":
        print("Thanks for playing!")
        break