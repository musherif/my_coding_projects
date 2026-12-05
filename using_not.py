age = int(input("what your age: "))
id_card = True
if age >= 18:
    if id_card == True :
        print("you can have ur seat")
        if id_card == True and age == 18:
            print("the program is for you")
        else:
            print ("age below amde above are not invited")
    else:
        print("ur id card is required")
else:
    print("you are not qualify")

