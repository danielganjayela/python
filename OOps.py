#1 oops meaning:a class contains attributes or variables and methods or functions
#that can manipulate data                       ***(imp)
#2 a class is the blue print of an object
#3 an object is an initiation of the class
#4 methods are functions dfine inside the body of the function

#oops syntax:
'''class classnmae():
    name="daniel"
    age=22
    place="vja"
    def fname(self):
        print(statements...)
a=classname()
a.fname()'''

#class declaration
'''class details():
    name='daniel'
    age=22
    place="vja"
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display'''

#object instantiation''' (instant we can cretae data)
'''class details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.data("daniel",23,"vja")
a.display()
b=details()
b.data("helo",39,"t20 in kkr")
b.display()'''

#object initialization'''
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details("daniel",25,"vja")
a.display()


a=(input("entt the name:"))
b=int(input("enter the age:"))
c=input("enter the city:")
class details():
    def __init__(self,name,age,place):  
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details("daniel",33,"vja")
a.display()'''
    



class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details(input("name"),int(input("age")),input("place"))
a.display()
    




























                                         







































