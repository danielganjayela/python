#method overloading
'''class New():
    def sum(self, a=None, b=None, c=None):
        if a!=None and b!=None and c!=None:
            print("The sum is ", a+b+c)
        elif a!=None and b!=None:
            print("The product is ", a*b)
        else:
            print("Program ends......")
x=New()
x.sum()
x.sum(2,3,5)
x.sum(6,3)

#method overriding
class Animal():
    def speak(self):
        print("Animals can make sounds")
class Dog():
    def speak(self):
        print("Dog barks")
a=Animal()
b=Dog()
a.speak()
b.speak()
Animal.speak(a)
a.speak()
Animal.speak(a)




#Inheritance
#Single inheritance
class RBI():
    cash=100000
    @classmethod
    def available_cash(cls):
        print("available_cash is :",cls.cash)
        print("available_cash is :",RBI.cash)
class SBI(RBI):
    pass
class HDFC(RBI):
    cagh=50000
    @classmethod
    def new_cash(cls):
        print("New cash is ",cls.cash+cls.cash)
        print("New cash is ",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()


class Bike():
    def speed(self):
        print("")
class Car():
    def speed(self):
        print("")
a=Bike()
b=Car()
a.speed()
b.speed()
Animal.speak(a)



class Father():
    Weight=75
    @classmethod
    def weight(self):
        print("Weight:",self.Weight)
class Mother():
    Height=6.2
    @classmethod
    def height(self):
        print("Height:",self.Height)
class Kid():
    age=20
    @classmethod
    def dob(self):
        print("DOB:",self.age)
a=Kid()
a.dob()
a.height()
a.weight()

#multiple inheritance
class Father():
    def height(self):
        print("height is 5.5")
class Mother():
    def weight(self):
        print("Weight is 60kg")
class Kid(Father, Mother):
    def DOB(self):
        print("Just Born......")
a=Kid()
a.height()
a.weight()
a.DOB()

#Multilevel-inheritance
class Grand_Parent():
    def land(self):
        print("Land")
class Parent(Grand_Parent):
    def house(self):
        print("House")
class Child(Parent):
    def vehicle(self):
        print("Vehicle")
a=Child()
a.land()
a.house()
a.vehicle()



#encapsulation: means ,multiple convert into single
#publicdata()
class parent():
    publicdata=10
    def publicmethod1(self):
        print(self.publicdata)   #multiple methods has convert into single term(capsule)
class child(parent):
    def publicmethod2(self):
        print(self.publicdata)
obj1=child()
obj1.publicmethod1()
obj1.publicmethod2()
    

#_protecteddata
class parent():
    _protecteddata=100
    def method1(self):
       print(self._protecteddata)
class child(parent):
    def method2(self):
        print(self._protecteddata)
obj1=parent()
obj1.method1()
obj2=child()
obj2.method2()
print(obj1._protecteddata)


#__privatedata
class parent():
    __privatedata="daniel"
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
obj1=parent()
obj1.method1()
obj2=child()
obj2.method2()'''

#ABSTRACTION:
'''#abstraction:we need only necessary information from user
the process of handling complexity by hidding unnecessary information from user is called abstraction
#class:
if a class contains one or more than abstractmethods is called abstract class
#abstraction method
:if the method is declared without implementation is called abstractmethod'''

#abstraction:
'''class A():
    def method1(self):
        pass
obj1=A()
obj1.method1()'''

'''class A():
    def method1(self):
        print("hello")
obj1=A()
obj1.method1()'''


'''from abc import ABC,abstractmethod
class A(ABC):
    def method1(self):
        print("hello html")
obj1=A()
obj1.method1()'''
        

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("hello html")
obj1=A()
obj1.method1()'''

#abstract class:
'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):                 
        pass
    def method2(self):
        print("method2 is completed")
    def method3(self):
        pass
class b(A):
    def method1(self):
        print("method1 is implemented")
    def method3(self):
        print("method3 is implemented")
obj1=b()
obj1.method1()
obj1.method2()
obj1.method3()'''

        
    







































    


























