Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="we are all in the dubai"
a[18]
'd'
a[22]
'i'
a='psychology is a part of  medical"
SyntaxError: unterminated string literal (detected at line 1)
a="psycology is the part of medical"
a[31]
'l'
a[12]
' '
a[21]
' '
a[17]+a[18]+a[19]+a[20]
'part'
#negative indexing

a="my dad is my strength"
a[21]
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    a[21]
IndexError: string index out of range
a[-21]
'm'
a[[-9]
  a[-9]
  
SyntaxError: '[' was never closed
a[-4]
  
'n'
a[-21]+a[-20]+a[-19]+a[-18]+a[-17]
  
'my da'
a[-8]
  
's'
#slicing
  
a="beautiful is better than ugly"
  
a[0:9]
  
'beautiful'
a[13:19]
  
'better'
>>> a[25:29]
...   
'ugly'
>>> b="vizag is a city of destiny'
...   
SyntaxError: unterminated string literal (detected at line 1)
>>> b="vizag is a city of destiny"
...   
>>> a[19:26]
...   
' than u'
>>> b[19:26]
...   
'destiny'
>>> a[0:5]
...   
'beaut'
>>> b[0:5]
...   
'vizag'
# >>> a[11:15]
...   
's be'
>>> b[11:15]
...   
'city'
>>> c="goa is very cool"
...   
>>> c[7:11]
...   
'very'
>>> c[12;16]
...   
SyntaxError: invalid syntax
>>> c[12:16]
...   
'cool'
>>> c[0:4]
...   
# 'goa '
