import random

from card import Card


class Deck:
    def __init__(self):
        self.cards = []
        self.create_deck()

    def create_deck(self):
        colors = ["Hearts ♡", "Diamonds ♢", "Clubs ♧", "Spades ♤"]
        values = range(2, 15)
        for color in colors:
            for value in values:
                new_card = Card(value, color)
                self.cards.append(new_card)

    def shuffle(self):
        random.shuffle(self.cards)

    def draw_card(self):
        card = self.cards[0]
        self.cards.remove(card)
        return card