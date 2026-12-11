class Card:
    def __init__(self, value, color):
        self.value = value
        self.color = color

    def __str__(self):
        RED = "\033[91m"
        WHITE = "\033[97m"
        RESET = "\033[0m"

        if "Hearts" in self.color or "Diamonds" in self.color:
            text_color = RED
        else:
            text_color = WHITE

        return f"{text_color}{self.name(self.value)} of {self.color}{RESET}"

    def name(self, value):
        names = {11: "Jack", 12: "Queen", 13: "King", 14: "Ace"}
        return names.get(value, str(value))