import pymysql
from datetime import datetime
from deck import Deck
from player import Player

while True:
    player_name = input("Enter your name: ").strip()
    if player_name:
        break
    print("Name cannot be empty!")

player = Player(player_name)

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

        guess = input("Higher or lower? (h/higher or l/lower): ").strip().lower()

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

    try:
        connection = pymysql.connect(
            host="127.0.0.1", user="root", password="", database="hogerlager"
        )

        with connection:
            with connection.cursor() as cursor:
                query = (
                    "INSERT INTO resultaten (spelernaam, score, gespeeld_op) "
                    "VALUES (%s, %s, %s)"
                )
                cursor.execute(query, (player.name, player.score, datetime.now()))
            connection.commit()

            print("\n--- Top 5 Highscores ---")
            with connection.cursor() as cursor:
                query = (
                    "SELECT spelernaam, score FROM resultaten "
                    "ORDER BY score DESC LIMIT 5"
                )
                cursor.execute(query)
                for spelernaam, score in cursor.fetchall():
                    print(f"{spelernaam}: {score}")

    except pymysql.MySQLError:
        print("Database niet bereikbaar, score niet opgeslagen.")

    while True:
        again = input("Play again? (Yes/No): ").strip().lower()
        if again == "yes":
            break
        elif again == "no":
            print("Thanks for playing!")
            break
        else:
            print("Invalid input! Choose Yes or No.")

    if again == "no":
        break