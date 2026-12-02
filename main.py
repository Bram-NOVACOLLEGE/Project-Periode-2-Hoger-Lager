from deck import Deck
from player import Player

deck = Deck()
deck.shuffle()

player = Player("Player 1")

first_card = deck.draw_card()
print("First card:", first_card)

guess = input("Higher or lower? (h/l)")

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

print("Score:", player.score)