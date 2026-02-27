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

#method overloading
class new():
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
x.sum()





























        
