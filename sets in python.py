Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#tuple
a="anjaneyulu"
len(a)
10
#count
b="rakesh","rajkumar"
b.count("a")
0
b.count(a)
0
b.count("rakesh")
1
c="daniel"
c.index("d")
0
#sets
a={3,5.6,"python",5+9j,true,false}
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a={3,5.6,"python",5+9j,true,false}
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> 
... #sets
... a={3,5.6,"python",5+9j,"true","false"}
>>> print(a)
{(5+9j), 3, 5.6, 'python', 'true', 'false'}
>>> type(a)
<class 'set'>
>>> a={4,8,6,5,7}}
SyntaxError: unmatched '}'
>>> #is sub set
>>> a={1,2,3,4,5,6,7}
>>> b={4,5,6,7}
>>> a.issubset(b)
False
>>> b.issubset(a)
True
>>> #superset
>>> a={3,4,5,6,8}
>>> b={4,5,6}
>>> a.issuperset(b)
True
>>> b.superset(a)
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    b.superset(a)
AttributeError: 'set' object has no attribute 'superset'. Did you mean: 'issuperset'?
>>> b.issuperset(a)
False
>>> #union
>>> a={3,5,6,7,8,2,}
>>> b={21,34,56}
>>> a.union(b)
{2, 3, 34, 5, 6, 7, 8, 21, 56}
>>> b.union(a)
{34, 2, 3, 5, 6, 7, 8, 21, 56}
>>> #intersecion
>>> a={2,3,4,5,6,7,8}
>>> b={2,3,4}
a.intersection(b)
{2, 3, 4}
b.intersection(a)
{2, 3, 4}
