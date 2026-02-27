'''def cal():
    a=int(input("enter a number:"))
    b=int(input("enter b number:"))
    option=int(input(choose the option
                     1 add
                     2 sub
                     3 mul))
if option==1:
        print(a+b)
    elif option==2:
        print(a-b)
    elif option==3:
        print(a*b)
    else:
        print("invalid option")
cal()'''
                     
        
'''def add():
    print(a+b)
def sub ():
    print(a-b)
def mul():
    print(a*b)
    a=int(input("enter a number:"))
    b=int(input("enter b number:"))
    
 a=int(input("enter a number:"))
    b=int(input("enter b number:"))
    option=int(input(choose the option 1.add)'''



'''def bill():
    a=int(input("enter a no of friends:"))
    b=int(input("enter the amount:"))
    c=b//a
    print(c)
bill()'''

#keyword and positional arguments
'''def details(id,name,mailid):
    id=10
    name="daniel"
    mailid="daniel@gmail.com"
    print(id,name,maild)
details(id="id",name="name",mailid="mailid")'''

'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id="10",name="dinesh",mailid="d@005.com")
details(id="20",name="daniel",mailid="d@005.com")
details(40,"hrudairam","h@gmail,com")
details("asad","a@gmail.com",50)
details(mailid="v@gmail.com",id=60,name="vardhan")'''



 #default arguments:
'''def grocery(item,price):
    print("item is %s" %item)
    print("price is %d" %price)
    
grocery("sugar",100)'''


'''def grocery (item="rice",price=1500):
    print("item is %s" %item)
    print("price is %d" %price)
grocery()'''

'''def grocery(item="ghee",price):
    #non-def arg follows def arg
    print("item is %s" %item)
    print("price is %d" %price)
grocery(1500)'''

#task
#cake,price,qty
#cake,price,qty
'''def grocery(cake,price,qty):
    print("cake is %s" %cake)
    print("price is %.2f" %price)
    print("qty is %d" %qty)
grocery("sugar",100,30)'''


'''def grocery(cake="choco",price=1000,qty=40):
    print("cake is %s" %cake)
    print("price is %.2f" %price)
    print("qty is %d" %qty)
grocery()'''


'''def grocery(cake,price,quant=300):
    print("item is %s" %cake)
    print("price is %.2f" %price)
    print("quant is %d" %quant)
grocery("blueberry",5000)'''

'''def grocery(cake="black forest",price,qty):
    #non-def follows def arg
    print("cake is %s" %cake)
    print("price is %.2f" %price)
    print("qty is %d" %qty)
grocery(500,30)'''

'


#*arguments is used to unpack the values:
'''a=[1,2,3,4,6]
print(a)
print(*a)'''

'''b=[1,2,3,4,5,6,7]
print(b)
print(*b)'''

'''c={"year":2026,"month":2}
print(c)
print(*c)'''



#error because of variables only a,b,c given values is :1,2,3,4,
'''a,b,c=2,3,4,5,6,7,8
print(a)
print(b)
print(*c)'''


'''a,b,c=1,2,3
print(a)
print(b)
print(c)'''

#in numbers
'''a,*b,c=2,3,4,5,6,7
print(a)
print(*b)
print(c)'''

#in string
'''*a,b,c="codegnan"
print(*a)
print(b)
print(c)'''


'''a,*b,c="codegnan"
print(a)
print(*b)
print(c)'''
































































    


    
    





























                



                    
      
