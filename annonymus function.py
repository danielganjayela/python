#annonymus function: are nameless function.we use a keyword
#write a function to calculate 2*x+5 where x=5??
def h(X):
    print(2*X+5)
h(10)


'''def hello():
    print(2*x+5)
x=int(input("ent the num:"))
hello()'''

#syntax
#a=lambda arg:expr
'''a=lambda X:2*X+5
print(a(5))'''

'''a=int(input("a value"))
b=lambda X:2*X+5
print(b(a))'''

#multi
'''a=lambda x,y:x*y
print(a(3,5))'''

'''a=int(input("ent the num:"))
b=int(input("entr the another num:"))
c=lambda x,y:x*y
print(c(a,b))'''


'''a=lambda x:"codegnan".upper()
print(a(a))'''


'''a=lambda x:"python course".title()
print(a(a))'''


'''a=input("enter first name:")
b=input("enter second name:")
c=lambda x:a+"  "+b
print(c(c))'''

#in list[exp.....collection]
'''a,b=input("enter the names").split(",")
c=lambda a,b:(a+" "+b).title()
print(c(a,b))'''

'''a,b=[x for x in input("enter the naes").split(",")]
c=lambda a,b:(a+"  "+b).title()
print(c(a,b))'''


#filter()
'''a=[10,20,23,28,30,35,40,50,60,70,86,96,99,100]
if a%2==0:      #error
    print(a)'''

'''a=[1,2,3,4,5,6,7,8,9]
for i in a:
    if i%2==0:
        print(i)'''

'''b=list(filter(lambda x:x%2==0,a))
print(b)

c=set(filter(lambda x:x%2==0,a))
print(c)'''
    


#map()->eac object from a collection and forms a new object
'''a=[2,5,7,9,11,15,20,30]
b=[1,3,6,13,20,40,60,80]
c=list(map(max,a,b))
print(c)

d=list(map((min,a,b)))
print(d)


n=int(input("enter elements:"))
d={}
for i in range(n):
    key=input("enter key")
    value=int(input("enter value:"))
    d[key]=value
print(d)'''

       
'''a=int(input("entr n:"))
b=input("values")
c=" ".join(a,b)
print(c)



#[],(),set(),{}
a=[]
print(type(a))
b=()
print(type(b))
c=set()
print(type(c))
d={}
print(type(d))

a=[[],(), set(),{}, " " , None,3,3.4,True,False]
print(map(filter(None,a)))

#map()->each object form a collection and forms a new
a=[2,5,7,9,11,15,20,30]
b=[1,3,6,13,20,40,60,80]
c=list(map(max,a,b))
print(c)

d=list(map(min,a,b))
print(d)

a=input("name1:")
b=input("name2:")
print(a+b)

a,b=input("Enter the names:").split()
print(a+b)

a,b=[x for x in input("Enter the names:").split()]
print(a+b)

a=int(input("a value:"))
b=int(input("b value:"))
print(a+b)

a,b=[int(x) for x in input("Enter the values").split()]
print(a+b)

a,b=int(input("Enter the values:")).split()
print(a+b)#error

a,b=map(int,input("Enter the values:").split())
print(a+b)

a,b=map(str,input("Enter the values:").split())
print(a+b)

a=list(map(int,input("Enter the values:").split()))
print(a)'''

#task
#dict format
'''class contactManagement():
    def __init__(self):
        self.contact={}
    def add(self):
        name=input("Enter name:")
        if name in self.contact:
            print("contact already exits!!!")
            return
        mobile=int(input("Enter mobile number:"))
        mail=input("Enter mail:")
        self.contact[name]={
            "mobile":mobile,
            "mail":mail
            }
        print("Contact added successfully!!!")
    def update(self):
        name=input("Enter a name to update:")
        if name not in self.contact:
            print("Contact not found")
            return
        print("Old number:",self.contact[name]["mobile"])
        new_number=int(input("Enter new number:"))
        self.contact[name]["mobile"]=new_number
        print("Mobile number Updated successfull!!!")
    def list_contact(self):
        if not self.contact:
            print("No contacts available.")
            return
        for name,details in self.contact.items():
            print("Name:",name)
            print("Mobile:",details["mobile"])
            print("Email:",details["mail"])
    def delete(self):
        name=input("Enter name to delete:")
        if name in self.contact:
            del self.contact[name]
            print("Contact deleted successfull!!!")
        else:
            print("Contact not found")
        
    def main(self):
        while True:
            print(
            1.Add contact
            2.Update contact
            3.list of contact
            4.Delete contact
            5.Exit)
            option=int(input("Choose the option:"))        
            if option==1:
                self.add()
            elif option==2:
                self.update()
            elif option==3:
                self.list_contact()
            elif option==4:
                self.delete()
            elif option==5:
                print("Exiting program!!!!!!!!!")
                break
            else:
                print("Invaild options! Try again")
c=contactManagement()
c.main()'''

#list format

































            
            







