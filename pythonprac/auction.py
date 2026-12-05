user_bid = {}
def bid_checker():
    if_user_bid = False
    while not if_user_bid:
        name = input("what's your name: ")
        bid = int(input("enter your bid price: "))
        user_bid[name] = bid
        another_name = input('is there another bider if yes enter "yes" if not enter "no"')
        if another_name == "no":
            if_user_bid = True
            #print("no more bider")
bid_checker()
print(user_bid)
count = 0
winner = ""
for anyone in user_bid:
    if user_bid[anyone] > count:
        count = user_bid[anyone]
        winner = anyone
print(f"the winner is {winner} with {count} bid")