#diff b/w _and__
'''class employee():
    def __init__(self):
        self.name="daniel"
        self._mailid="daniel@gmail.com"
        self.__salary=10000  #private variable we use __
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee__salary)   #print(a.__salary)'''
        

'''class employee1():
    def __init__(self):
        self.name="daniel"
        self._mailid="daniel@gmail.com"
        self.__salary=10000  #private variable we use __
class employee2():
    def __init(self):
        self.name="ram"
        self._mailid="ram@gmail.com"
        self.__salary=20000
a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
print(a._employee1__salary)   #print(a.__salary)
b=employee2()
print(dir(b))
print(b.name)
print(b._mailid)
print(b._employee2__salary)'''


#operator overloading
'''a=2;b=5                #the operator works among the condition
print(a+b)
print(a.__add__(b))
print(a.__add__(30))
print(a.__sub__(1))
print(a.__sub__(b))
print(a.__mul__(b))
print(a.__mul__(4))
print(a.__pow__(2))#print(a.__div__(2))

print(a.__ge__(b))
print(a.__ge__(2))
print(a.__le__(3))
#in list add is used to merge
a=[1,2,3,4,5];b=[6,7,8,9,10]
print(a.__add__(b))
print(a.__getitem__(4))
print(b.__getitem__(4))
a="code";b="gnan"
print(a.__add__(b))
a="dani";b="hawala"
print(a.__add__(" "+b))'''

#operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(4)
y=B(5)
#x=4
#y=6
print(x+y)'''
        


'''class A():
    def __init__(self,a):
        self.a=a
    def __sub__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(6)
y=B(4)
print(x+y)'''

#method overloading
'''class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("product is",a*b)
        else:
            print("program ends....")
x=new()
x.sum()
x.sum(2,3,4)
x.sum(6,5)
x.sum()'''

#method overriding''
class animal():
    def speak(self):
        print("animals can make sounds:")
class dog():
    def speak(self):
        print("dog barks")
a=animal()
b=dog()
a.speak()
b.speak()

    



































































        
