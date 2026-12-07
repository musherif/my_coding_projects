import random as ran

num_list =  ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

letter_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

sym_list =['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`', '{', '|', '}', '~']

num_want = int(input("how many number would you want in the password: "))

letter_want = int(input("how many letter would you want in the password: "))

sym_want = int(input("how many symbols would you like in the password: "))

num = ''

for n in range(1,num_want +1):
	numb = ran.choice(num_list)
	num +=  numb
letters = ''
for l in range(1,letter_want+1):
	letter = ran.choice(letter_list)
	letters += letter
sym = ""
for s in range(1,sym_want + 1):
	syms = ran.choice(sym_list)
	sym += syms
pre_password = sym + letters + num
list_password = list(pre_password)
ran.shuffle(list_password)
print(list_password)
password  = ''.join(list_password)
print(password)
