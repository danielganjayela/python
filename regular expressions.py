#regular expression(regrex)
'''a="codegnan is in vijayawada"
print(a)

a="codegnan\nis\tin\nvja"
print(a)'''

#rstring
'''a=r"codegnan\nis\tin\nvja"
print(a)'''

#compile(),search(),findall().split(),sub()
#sequence chracters:
'''\w->it matches alphanumeric   
\w->it matches non-alphanumeric   
\d->it matches any digit          
\D->it matches non -digit         
\s->it represent white spaces     
\S->it represents non-white spaces'''


#compile()


'''a="maths map cat code cash money nat cap dog donkey"
b=re.compile(r"m\w\w\w\w")
print(b)'''

#search
'''c=b.search(a)
print(c)'''

'''d=re.search(r"m\w+",a)
print(d)

#findall
e=re.findall(r"m\w+",a)
print(*e)'''

#split()
'''x=re.split(r"m\w",a)
print(x)'''

'''y=re.split(r"\s",a)
print(y)

z=re.split(r"\S",a)
print(z)'''


#sub
'''d=re.sub(r"maths","science",a)
print(d)'''

'''import re
a="year 2026 month 3 date 4"
b=re.findall(r"\d+",a)
print(b)'''


'''a="year 2026 month 2 date 15"
b=re.findall("\D+",a)
print(b)'''

#bmi
while True:
    
    height=float(input("entr the height in meters:"))
    weight=float(input("ent weight in kg:"))
    bmi=weight/(height**2)
    print("your bmi is",round(bmi,2))
    if bmi<=18.5:
        print("under weight")
    elif bmi>=18.5:
        print("u are under healthy weight")
    elif bmi>=29.5:
        print("under over weight")
    else:
        print("obesity")





























