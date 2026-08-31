# create list

ls = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine']

# accept the input from the user

nos = input('enter number:')

#checking number data type

print (type(nos))

#split the sting into chunks

for x in nos: 
    print(ls[int(x)], end = " ")


