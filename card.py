class Card:
    def __init__(self, value, color):
        self.value = value
        self.color = color

    def __str__(self):
        return f"{self.name(self.value)} of {self.color}"

    def name(self, value):
        names = {11: "Jack", 12: "Queen", 13: "King", 14: "Ace"}
        return names.get(value, str(value))
