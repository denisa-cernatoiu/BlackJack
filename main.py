import random
import art
print(art.logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def blackjack():
    if input("Type 'y' to start a game or 'n' to stop: ") == "n":
        return
    else:
        print("\n" * 25)
        rerun = True
        dealer_cards = random.sample(cards,1)
        player_cards = random.sample(cards,2)

        print(f"Your cards: {player_cards}, current score: {sum(player_cards)}")
        print(f"Computer first card: {dealer_cards[0]}")
        while rerun:

            if (sum(player_cards)) > 21 :
                print("Over 21. You lose!")
                break

            elif input("Type 'y' to get another card or 'n' to pass: ") == "n":
                print(f"Your final hand: {player_cards}, final score: {sum(player_cards)}")
                while sum(dealer_cards) < 17:
                    dealer_cards.append(random.choice(cards))
                print(f"Computer final hand : {dealer_cards}, final score: {sum(dealer_cards)}")
                if sum(dealer_cards) > 21:
                    print("Over 21. Computer lost.")
                elif sum(player_cards) > sum(dealer_cards):
                    print("You win!")
                elif sum(player_cards) == sum(dealer_cards):
                    print("Tie!")
                else:
                    print("You lose!")
                rerun = False

            else:
                player_cards.append(random.choice(cards))
                print(f"Your cards: {player_cards}, current score: {sum(player_cards)}")
                print(f"Computer first card: {dealer_cards[0]}")

        blackjack()

blackjack()