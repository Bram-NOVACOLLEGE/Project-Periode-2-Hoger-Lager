import random


class Card:
    def __init__(self, value, color):
        self.value = value
        self.color = color

    def __str__(self):
        return f"{self.name(self.value)} of {self.color}"

    def name(self, value):
        names = {11: "Jack", 12: "Queen", 13: "King", 14: "Ace"}
        return names.get(value, str(value))


class Deck:
    def __init__(self):
        self.cards = []
        self.create_deck()

    def create_deck(self):
        colors = ["Hearts", "Diamonds", "Clubs", "Spades"]
        values = range(2, 15)
        for color in colors:
            for value in values:
                new_card = Card(value, color)
                self.cards.append(new_card)

    def shuffle(self):
        random.shuffle(self.cards)


deck = Deck()
deck.shuffle()

for card in deck.cards:
    print(card)

print(f"Total number of cards: {len(deck.cards)}")