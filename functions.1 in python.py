#imp:fuctions:a function is a block of organized,reusable code and that is used to perform a single or multiple task
#python gives in built functions like print,u can make ur own function also these are called user dfined functions
#function blocks begin with the keyword def,followed by the functin name parenthasis(())
#functions
'''a=10
b=20
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)'''

'''a=100
b=200
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)'''

'''a=1000
b=2000
print("the sum is",a+b)
print("the difference is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):
    print("the sum is",a+b)
    print("the difference is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the modulus is",a%b)
    print("the floor division",a//b)
    print("power is", a**b)
calculate(10,20)
calculate(100,200)
calculate(2,3)'''


'''def add (a,b):
    c=a+b
    print(c)
add(6,7)'''

'''#recursion
def sub ():
    a=int(input("enter the 1 number:"))
    b=int(input("enter the 2 number"))
    print(a-b)
sub()
sub()'''



'''def add ():
    a=int(input("enter the 1 number:"))
    b=int(input("enter the 2 number"))
    print(a+b)
add()
add()'''


'''def fullname():
    fname=input("first name:")
    lname=input("second name:")
    print((fname+" "+lname).title())
fullname()
fullname()'''
#print&return
#print:just shows the human user output in a console
#return:is akeyword return is used to  terminate function and gives back a value for the function

'''def cal(a,b):
    print(a*b)
cal(4,3)'''


'''def cal(a,b):
    return a*b
print(cal(5,4))'''


#difference btwn print and return:
#print v/s return:
def cal (a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
    #return (c)
    #return (d)
    return (e)
print(cal(5,4))































    






