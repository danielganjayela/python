#list comprehension: list comprehension can be re written possible as a for loop it is executed in single line
#for loop cannot be  possible rewritten in list comprehension
'''a=["codegnan","python","course"]
b=str(a)
c=b.upper()
print(c)'''


'''a=["daniel","ram","barath"]
for i in a:
    print(i.upper(),end=" ")'''


#syntax
#a=[exp for var in collection/range]]
'''a=[i.upper() for i in a]
print(a)'''


'''a=["vja","vizag","bng"]
b=str(a)
c=b.upper()
print(c.title(),end=" ")'''

'''a=['vja','vizag','bng']
a=[i.title() for i in a]
print(a)'''


'''=a[1,2,4,6,7,8]
a=[i*i for i in a]
a=[i**2 for i in a]
a=[pow (i,2) for i in a]
print(a)'''

'''#if usage in list comprehension
a=[i for i in range(16) if i%2==0]
print(a)'''



'''a=[i*i for i in range(16) if i%2==0]
print(a)'''

'''a=[i*i for i in range(16) if i%2!=0]
print(a)'''


'''a=["apple","mango","banana","kiwi","berry","dragon"]
c=[i for i in a if "a" in i]
print(c)'''


'''a=["apple","mango","banana","kiwi","berry","dragon"]
c=[i for i in a if "a" not in i]
print(c)'''


'''#no-elif usage in list comprehension
#if-else usage in list comprehension
a=[i**2 if i%2==0 else i*5 for i in range(50)]
print(a)'''


'a=["daniel","ram","bharath"]
b=str(a)
c=b.title()
print(c)'''


'''a=["daniel","ram","bharath"]
for i in a:
    print(i.capitalize(),end=" ")'''


#list comprehension:
'''a=[1,2,3,4,5]
a=[i*i for i in a]
print(a)'''

'''a=["dani","ramu","john"]
b=[i.upper() for i in a]
print(b)'''

'''a=[1,2,3,4,5,6]
a=[pow(i,3) for i in a]
print(a)'''

#if usage in list comprehension
'''a=[i for i in range(1,30) if i%2==0]
print(a)'''


'''a=[i for i in range(1,30) if i%2!=0]
print(a)'''

'''a=[i*i for i in range(1,9) ]
print(a)'''

'''a=[i**3 for i in range(1,10)]
print(a)'''

'''a=["mango","orange","carrot","almond","berry","kiwi"]
b=[i for i in a if "a"  in i]
print(b)'''

'''a=["mango","orange","carrot","almond","berry","kiwi"]
b=[i for i in a if "a" not in i]
print(b)'''



'''b=[i**3 for i in range(1,8) ]
print(b)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
d=[a[i]+b[i]for i in range(len(a))]
d=[a[i]+b[i]for i in range(5)]
print(d)'''


'''a=[1,2,3,4,5,8]
b=[2,3,4,5,6,6]
c=[a[i]*b[i] for i in range(6)]
print(c)'''


a=[i*i if i%2==0 else i*5 for i in range(5)]
print(a)


a=[1,2,3,4,5]
b=[5,4,3,2,1]
d=[a[i]+b[i]for i in range(5)]
d=[a[i]+b[i]for i in range(len(a))]
print(d)
