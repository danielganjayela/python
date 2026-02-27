#global: is outside and local variable : is inside variables
#a variable inside and outside   the functipn  global and lo
#a variable is defined above the function and is accesible to the entire global space is called global space
#and a variable inside the function is called global variable

#first case of global variable
'''a=3   #global means  the variable in outside
def check1():
    print("inside value is",a)
check1()
print("outside value is",a)'''

#second case of local variable
'''a=2
def check2():    #local means a variable is inside
    a=5
    a=a**2
    print("inside value is",a)
check2()
print("outside value is",a)'''

#third case of both global and local varibles
'''a=4
b=7
def check3():
    a=5
    print("inside the value is",a)
    a=10
    print("updated value is",a+5)
    b=13  #local variable
    b=b+a
    print("value of b is",b)
check3()
print("a value is",a)
print("b value is",b)'''


#usage of gobal keyword #the variable change inside to outside   
#or outside to inside and carry the updated value in the outside

'''a=8
def final():
    global a     #we can use global a,b also
    print("inside the value is",a)             #final
    a=4
    print("updated value is",a)
    global b
    b=12
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("'b value is",b)'''



#no tuple comprehensions in above cases if we remove both round parenthasis
#an keep parenthasis and outcome is generated

#generators
#a=[expr for var in collection/range]
'''a=[i for i in range(16)]
print(a)
print(type(a))'''  #list comprehension

'''a=(i for i in range(21))
print(a)
print(*a) #we give the *generator
print(type(a))'''

'''a=(i for i in range(1,10,2))
print(a)
print(list(a))
print(type(a))'''


'''a=(i for i in range(1,10))
print(a)
print(list(a))#list convert into generator
print(type(a))'''


'''a=(i for i in range(1,10))
print(a)
print(tuple(a))
print(type(a))'''

'''a=(i for i in range(1,10))
print(a)
print(set(a))
print(type(a))'''



'''a=(i for i in range(1,10))
print(a)
print(dict(a))
print(type(a))'''



#generators (main concept) 

#a generator is also a function which can be use iterator(loop) by producing
#group of values, where we use yield keyword
#yield vs return
#return will terminate the function where as an yield can pass the function and go on with every succesive iterations

'''a,b=[int(x) for x in input("enter the values:").split(" ")]
def check(a,b):
    while a<b:    # while is use in loop just iterate
        yield a
        a=a+1     #use 2 times yield (1 1 2 2 3 3)
        yield a
print(*check(a,b))'''
    
        
'''a,b=[int(x) for x in input("enter the values:").split(" ")]
def check(a,b):
    while a<b:  
        a=a+1      #return will terminate the function
        return a
print(check(a,b))'''

#diff b/w yield and return
'''def mygen():
    #return "python"
    #return "java"
    #return "c"
    return "python","java","c++"
print(*mygen())'''

'''def mygen():
    yield "viz"
    yield "vja"
    yield "hyd"
print(*mygen())'''


'''#next()























































































