print(' """"" welcome to noble store """""" ')
product = {"Jersey": 12000,
           "Jean": 8000,
           "Cap": 5000,
           "T-shirt": 6000,
           "Short" : 4500,
}
reveal_purchases = {}
def customer_cart ():
        for each in product:
            if each == purchase and purchase in product:
                refil_purchases[each] = product[each]
                return product[each]
        return 0 
total_price = 0
total_purchase = int(input("how many product u have in ur cart : "))
print(product)
while total_purchase != 0:
    purchase = input ("what are the product you purchasing ? ").capitalize()
    total_purchase -= 1
   # total_price = 0
    price = customer_cart()
    total_price += price
print(f"Thanks for your patronizing these are the list of yout purchases {refil_purchases}")            
print(f"the total amount of your purchases is {total_price}")
