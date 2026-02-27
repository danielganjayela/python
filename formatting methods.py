Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#formatting
#format
a="daniel"
b="sarah"
print("hii {}{}".format(a,b))
hii danielsarah
print('hello {}   {}.format(a,b))
      
SyntaxError: unterminated string literal (detected at line 1)
print("hello {}  {}".format(a,b))
      
hello daniel  sarah
#fstring
      
a="daniel"
      
b="henry"
      
print(f"hii {a}{b}")
      
hii danielhenry
print(f"hii {a} {b}")
      
hii daniel henry
a="4"
      
b="7"
      
print("hello" {} {}.format(a,b))
      
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("hello {}{}".format(a,b))
      
hello 47
print("hello {} {}".format(a,b))
      
hello 4 7
#fstring
      
#means formatting string
      
a="4"
      
b="5"
      
print(f"hello {a}{b}")
      
hello 45
print(f "hello {a}  {b}")
      
SyntaxError: invalid syntax
print(f"hello {a}{b}")
      
hello 45
print(f"hello {a}  {b}")
      
hello 4  5
a="gum"b="sun"
      
SyntaxError: invalid syntax
a="gum"
      
b="sun"
      
print("hello {} {}" (a,b))
      
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    print("hello {} {}" (a,b))
TypeError: 'str' object is not callable
print("hello {]{}".format(a,b))
      
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    print("hello {]{}".format(a,b))
ValueError: unexpected '{' in field name
print("hello {} {}".format(a,b))
      
hello gum sun
#f string
      
a="yui"
      
b="yui"
      
print(f"doyy{a}{b}")
      
doyyyuiyui
print(f"hello{a}hello{b}")
      
helloyuihelloyui
print(f"hey{a} hey{b}")
      
heyyui heyyui
#format method
      
a="43"
      
b="34"
      
print("hello {} {}".format(a,b))
      
hello 43 34
#f string
      
print(f"hello {a}{b}")
      
hello 4334
print("the product is {}".format(c))
      
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    print("the product is {}".format(c))
NameError: name 'c' is not defined
#list[]
      
#list
      
a="good ,bad,danger"
      
a.append("c++")
      
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.append("c++")
AttributeError: 'str' object has no attribute 'append'
print(a)
    [2,4,5 'python''java' 'c++'
     
SyntaxError: multiple statements found while compiling a single statement
b=4.5
     
type()
     
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    type()
TypeError: type() takes 1 or 3 arguments
type(b)
     
<class 'float'>
type(a)
     
<class 'str'>
c="89"
     
type=(c)
     
a="ram,raju,rakesh"
     
a.append()
     
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    a.append()
AttributeError: 'str' object has no attribute 'append'
a.append("dani")
     
Traceback (most recent call last):
  File "<pyshell#59>", line 1, in <module>
    a.append("dani")
AttributeError: 'str' object has no attribute 'append'
#extend
     
a=["ram,raju,rai"]
     
a.ectend("bng","chennai")
     
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    a.ectend("bng","chennai")
AttributeError: 'list' object has no attribute 'ectend'. Did you mean: 'extend'?
a.extend(["bng,"chennai"])
          
SyntaxError: unterminated string literal (detected at line 1)
#insert
          
a=["ds,"ai","ml"]
   
SyntaxError: unterminated string literal (detected at line 1)
a=["ds" ,"ai","ml"]
   
a.insert(1,"python")
   
a.insert(2,"hello")
   
#index
   
a=["apple","banana","grapes"]
   
a.index("banana")
   
1
#sort
   
a=[8,9,4,2,3,7]
   
a.sort()
   
c=[6,7,8,9,4,5,3]
   
c.sort()
   
#reverse
   
a=["you" "are" "american"]
   
a.sort()
   
a.reverse()
   
a.reverse(a)
   
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    a.reverse(a)
TypeError: list.reverse() takes no arguments (1 given)
a.reverse("a")
   
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a.reverse("a")
TypeError: list.reverse() takes no arguments (1 given)
t=[5,6,8,4,2]
   
t.reverse()
   
#pop()
   
a=["java,"python","c++"]
   
SyntaxError: unterminated string literal (detected at line 1)
a.pop(1)
   
Traceback (most recent call last):
  File "<pyshell#87>", line 1, in <module>
    a.pop(1)
IndexError: pop index out of range
#remove
   
a=["pooja" "anitha" "sindhu"]
   
a.remove("pooja")
   
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    a.remove("pooja")
ValueError: list.remove(x): x not in list
a.remove("pooja")
   
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    a.remove("pooja")
ValueError: list.remove(x): x not in list
a["daniel","raju"]
   
Traceback (most recent call last):
  File "<pyshell#92>", line 1, in <module>
    a["daniel","raju"]
TypeError: list indices must be integers or slices, not tuple
#copy
   
#clear()
   
a=["ml","ai","ds"]
   
a.clear()
   
#len
   
a=("45","56")
   
len(a)
   
2
b=("daniel")
   
b.list()
   
Traceback (most recent call last):
  File "<pyshell#101>", line 1, in <module>
    b.list()
AttributeError: 'str' object has no attribute 'list'. Did you mean: 'ljust'?
c="rajuuuu"
   
len(c)
   
7
d="ran"
   
len("ran")
   
3
#count
   
a=("john","ram","joy")
   
a.count()
   
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    a.count()
TypeError: tuple.count() takes exactly one argument (0 given)
a.count("ram")
   
1
a.count("joy")
   
1
a.count("3")
   
0
a.count("2")
   
0
a=['c','c++','java']
   
#tuple
   
#tuple
   
a=(4,5.7,3+2j,"python"true,false)
   
SyntaxError: invalid syntax. Perhaps you forgot a comma?
a=(4,5.7,"python",4+9j,"true""false")
   
print(a)
   
(4, 5.7, 'python', (4+9j), 'truefalse')
type(a)
   
Traceback (most recent call last):
  File "<pyshell#119>", line 1, in <module>
    type(a)
TypeError: 'str' object is not callable
>>> type("a")
...    
Traceback (most recent call last):
  File "<pyshell#120>", line 1, in <module>
    type("a")
TypeError: 'str' object is not callable
>>> type(a)
...    
Traceback (most recent call last):
  File "<pyshell#121>", line 1, in <module>
    type(a)
TypeError: 'str' object is not callable
>>> len(a)
...    
5
>>> a.count("python")
...    
1
>>> a.count("true")
...    
0
>>> a.index("1")
...    
Traceback (most recent call last):
  File "<pyshell#125>", line 1, in <module>
    a.index("1")
ValueError: tuple.index(x): x not in tuple
>>> a.index()
...    
Traceback (most recent call last):
  File "<pyshell#126>", line 1, in <module>
    a.index()
TypeError: index expected at least 1 argument, got 0
>>> a.index()
...    
Traceback (most recent call last):
  File "<pyshell#127>", line 1, in <module>
    a.index()
TypeError: index expected at least 1 argument, got 0
