#variable length
#the arguments are automatically stores in tuple and we use star arguments

'''def check(*a):
    print(a)
    print(type(a))
check()
check(2,3,4,5,6)
b=[3,4,5,6,7]
check(*b)
c=(2,3,4,5,6)
check(*b)
d={"year":2026,"day":"fri"}
check(*d)'''

'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6)
check1(2,3,4,55.4,3.2)
check1(2,3,4,6,7,2.3,4.5,"daniel")'''

#double star arguments #kwargs
def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[1,2,3,4,5],"names":["daniel","ram","rakesh"],"places":["vja","hyd","viz"]}
details(**d)

def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
details()
d={"idnos":[10,20,30],"names":["daniel","ram","rakesh"],"places":["vja","hyd","viz"]}
details(**d)



#both * and ** usage
'''def final(*a,**b):
    d=1#creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,3.4,4.5)
final(*data)
details={"idnos":[10,20,30],"names":["daniel","ram","rakesh"],"places":["vja","hyd","viz"]}
final(**details)
final(*data,**details)'''




          
































        
        
    
        

