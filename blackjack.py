import random
import itertools

rank = (2, 3, 4, 5, 6, 7, 8, 9, 10, 'Jack', 'Queen', 'King', 'Ace')
suit = ('♥', '♦', '♣', '♠')

#Create a deck of cards
deck = list(itertools.product(rank, suit))
print("Welcome to Blackjack!")
if input("Do you want to play? (Yes/No): ").lower() != 'yes':
    print("Goodbye!")
    exit()
else:
    print("Let's play!")

#Function to deal card
def deal_card():
    card = random.choice(deck)
    deck.remove(card)
    return card

#Format card
def format_card(card):
    return f"{card[0]} of {card[1]}"

#Function to calcuate the value of cards
def card_value(card_rank):
    value = 0
    if card_rank in ('Jack', 'Queen', 'King'):
        value = 10
    elif card_rank == 'Ace':
        value = 11
    else:
        value = int(card_rank)
    return value

#Fucntion to calculate total value of player's hand
def hand_value(hand):
    total_value = 0
    total_value = sum(card_value(card[0]) for card in hand)
    # Adjust for Aces
    ace_value = sum(1 for card in hand if card[0] == 'Ace')
    while total_value >21 and ace_value > 0:
        total_value -=10
        ace_value -=1
    return total_value

#Player action
def player_action(hand):
    while True:
        action = input("Do you want to 'hit' or 'stand'? ").lower()
        if action == 'hit':
            new_card = deal_card()
            hand.append(new_card)
            print(f"You drew: {format_card(new_card)}\nYour total: {hand_value(hand)}\n")
            if hand_value(hand) > 21:
                print("Bust! Dealer wins.")
                exit()
                return False
            elif hand_value(hand) == 21:
                return True
        elif action == 'stand':
                print("You chose to stand.\n")
                return True
        else:
            print("Invalid action. Please choose 'hit' or 'stand'.\n")                          

#Dealer action
def dealer_action():
    print(f"Dealer shows: {format_card(dealer_cards[1])}\nDealer total: {hand_value(dealer_cards)}\n")
    while hand_value(dealer_cards) < 17:
        new_card = deal_card()
        dealer_cards.append(new_card)
        print(f"Dealer drew: {format_card(new_card)}\nDealer total: {hand_value(dealer_cards)}\n")

#Gameplay begins

print("Dealing cards...\n")
#Deal cards to both but dealer only shows one card
player_cards = [deal_card(), deal_card()]
dealer_cards = [deal_card(), deal_card()]
print(f"Your cards: {format_card(player_cards[0])}, {format_card(player_cards[1])}\nYour total: {hand_value(player_cards)}\n")
print(f"Dealer's card: {format_card(dealer_cards[0])}\n")

#If player has blackjack they win
if hand_value(player_cards) == 21:
    print("Blackjack! You win!")
    exit()

#If cards are the same, the player has an option to split
if player_cards[0][0] == player_cards[1][0]:
    while True:
        split = input("Do you want to 'split'? ").lower()
        if split == 'yes':
            first_hand = [player_cards[0]]
            second_hand = [player_cards[1]]
            print("\n----Playing First Hand----\n")
            player_action(first_hand)
            print("----Playing Second Hand----\n")
            player_action(second_hand)
            print("----Dealer's Turn----\n")
            dealer_action()         
            total_1 = hand_value(first_hand)
            total_2 = hand_value(second_hand)
            dealer_total = hand_value(dealer_cards)
            print(f"Hand 1 total is {total_1} and Hand 2 total is {total_2}\nDealer total is {dealer_total}\n")
            if total_1 > 21 and total_2 > 21:
                print("Bust! Dealer wins.")
            elif dealer_total > 21:
                print("Dealer busted! You win.")
            elif total_1 > dealer_total and total_2 > dealer_total:
                print("You win on both hands!")
            elif total_1 < dealer_total and total_2 < dealer_total:
                print("Dealer wins both hands.")
            elif total_1 > dealer_total and total_2 < dealer_total:
                print("You win on Hand 1! You lose on Hand 2.")
            elif total_1 < dealer_total and total_2 > dealer_total:
                print("You lose on Hand 1! You win on Hand 2.")
            else:
                print("Push! It's a tie.")
            exit()
        elif split == 'no':
            break
        else:
            print("Invalid action. Please say 'yes' or 'no'. ")
    print(f"Dealer shows: {format_card(dealer_cards[1])}\nDealer total: {hand_value(dealer_cards)}\n")

#Continue with normal play if no split
player_turn = player_action(player_cards)
player_total = hand_value(player_cards)

#Dealers turn and winner is decided
dealer_turn = dealer_action()
dealer_total = hand_value(dealer_cards)
if player_total > 21:
    print("Bust! Dealer wins.")
elif dealer_total > 21:
    print("Dealer busted! You win.")
elif player_total > dealer_total:
    print("You win!")
elif player_total < dealer_total:
    print("Dealer wins.")
else:
    print("Push! It's a tie.")