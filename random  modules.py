#random module:
#to generate random numbers in python ,randing functions is used this function
#python defines a set of functions that are used to generate or manipulate random numbers
#to the random module

'''import random
a=random.sample(range(10,40),21) #sample uses multiple of values
print(a)'''

'''#randint
import random
a=random.randint(3,15)   #randint print only 1 value
print(a)'''

'''#choice
import random
a=[10,20,30,40,50]   #only print given values (a)
b=random.choice(a)
print(b)'''


#dice code
'''while True:
    import random
    a=int(input("enter the roll ofdice:"))
    b=random.randint(1,6)
    print(b)
    option=input("roll again?(yes/no)")
    if option=="yes":
        continue
    elif option=="no":
        break
    else:
        print("invalid")'''



