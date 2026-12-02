general_list = ["sheriff","atanda","shola","ade","muhammed"]
import random 
live = 6
display = []
decision = True
chosen_word = random.choice(general_list)
print(chosen_word)
for each in chosen_word:
		display +="_"
while decision:
    guess = input("you are to enter a number")
    for pos in range(len(chosen_word)):
        if chosen_word[pos] == guess:
            display[pos] = guess
            print(display)
    if guess not in chosen_word:
    	live -= 1
    	if live == 0:
    		decision = False
    		print("u have use up ur live,u loss")
    if "_" not in display:
     	decision = False
     	print(f"{ ''.join(display)}")
    