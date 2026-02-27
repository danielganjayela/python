Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#dict
a={"name":"daniel","year":2026,"class":12}
type(a)
<class 'dict'>
a.keys()
dict_keys(['name', 'year', 'class'])
a.values()
dict_values(['daniel', 2026, 12])
a.items()
dict_items([('name', 'daniel'), ('year', 2026), ('class', 12)])
print(a)
{'name': 'daniel', 'year': 2026, 'class': 12}
a={"name":"daniel","city":"vja"}
a["name"]
'daniel'
a["city"]
'vja'
a={"name":"dani","age":23,"city":"vja"}
a.update({"sch":"gmch",'friend":"rakesh"})
          
SyntaxError: unterminated string literal (detected at line 1)
a.update({"sch":"gmch","friend":"rakesh"})
          
a.update({"date":21,"day":1})
          
a
          
{'name': 'dani', 'age': 23, 'city': 'vja', 'sch': 'gmch', 'friend': 'rakesh', 'date': 21, 'day': 1}
#setdefault
          
a={"course":"python"}
          
a.setdefault("institute","codegnan")
          
'codegnan'
a
          
{'course': 'python', 'institute': 'codegnan'}
#pop
          
a={"food":"biryani","fruit":"mango"}
          
a.pop("food")
          
'biryani'
a
          
{'fruit': 'mango'}
a.popitem()
          
('fruit', 'mango')
#copy
          
a={"name":"daniel","mailid":"danielganjayela@gmail.com"}
          
a.copy()
          
{'name': 'daniel', 'mailid': 'danielganjayela@gmail.com'}
b=a.copy()
          
b
          
{'name': 'daniel', 'mailid': 'danielganjayela@gmail.com'}
len(a)
          
2
#clear
          
a.clear()
          
a
          
{}
a={"name":"daniel","class":11,"city":"vja"}
          
a.get("class")
          
11
a.get("name")
          
'daniel'
a={"name":"daniel","class":22,"name":"daniel"}
          
print(a)
          
{'name': 'daniel', 'class': 22}
a={"name":"daniel","class":22,"name":"daniel"}
          
a={"name":"daniel","class":22,"name2":"daniel"}
          
SyntaxError: multiple statements found while compiling a single statement
a={"name":"daniel","class":22,"name2":"daniel"}
print(a)
          
SyntaxError: multiple statements found while compiling a single statement
a
          
{'name': 'daniel', 'class': 22}

a={"name":"daniel","class":22,"name2":"daniel"}
a
          
SyntaxError: multiple statements found while compiling a single statement
a={"idnos":[10,20,30],"names":["daniel","ram","raju"]}
          
type(a)
          
<class 'dict'>
a.keys()
          
dict_keys(['idnos', 'names'])
a.values()
          
dict_values([[10, 20, 30], ['daniel', 'ram', 'raju']])
>>> a.items()
...           
dict_items([('idnos', [10, 20, 30]), ('names', ['daniel', 'ram', 'raju'])])
>>> a=[9,1,5,2,8,4,6,3,7,0]
...           
>>> #[7,6,4,3,0,9,8,5,2,1]
...           
>>> a1=[0:5]
...           
SyntaxError: invalid syntax
>>> a1=a[0:5]
...           
>>> a
...           
[9, 1, 5, 2, 8, 4, 6, 3, 7, 0]
>>> #1 slicing
...           
>>> #sort
...           
>>> 
>>> #reverse
...           
>>> a=[0:5]
...           
SyntaxError: invalid syntax
>>> a=a[0:5]
...           
>>> a
...           
[9, 1, 5, 2, 8]
>>> b=b[5:10]
...           
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    b=b[5:10]
KeyError: slice(5, 10, None)
>>> a=a[5:10]
...           
>>> a
...           
[]

