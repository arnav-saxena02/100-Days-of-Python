import art
print(art.logo)

def find_highest_bidder(bidding_dictionary):
    winner = ""
    highest_bid = 0
    for bidder in bidding_dictionary:
        bid_amount = bidding_dictionary[bidder]
        if bid_amount>highest_bid:
            highest_bid = bid_amount
            winner = bidder

    print(f"the winner is {winner} with the highest bid of {highest_bid}")

bid_dict = {}


continue_bidding = True
while continue_bidding:
    user_name = input("Enter your name:\n")
    user_name = user_name.strip()
    if not user_name or user_name in bid_dict:
        print("Please use a different, non-empty name.")
        continue
    bid = int(input("Enter a bid:\n$"))
    if bid <= 0:
        print("Please enter a positive bid.")
        continue
    bid_dict[user_name] = bid
    new_bid = input("Do you want to enter a new bid?? yes or no??\n").lower()
    if new_bid == "no":
        continue_bidding = False
        find_highest_bidder(bid_dict)
    elif new_bid == "yes":
        print("\n" * 20)
