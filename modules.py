#diff b/w module,library and package''
#module:a module in python is a single python file that contains python code
#2 it typically consists of functions ,classes,and varables that
can be used in other python scripts or programs
#3 examples of moduldes include math.py,random.py,or my module.py

#package:a package in python is directory it containing one or more python modules and an __init__.pyfile
the __init__.py file can be empty or contain initialyization code for the package
examples of packages include numpy,pandas,or djongo

#library__:libraries can consists of multiple modules and packages,organized to serve a particular purpose or domain#
#2 libraries can be standard library included with python or third oarty libraries that need to be installed separately
#3 examples of libraries such as requests,numpy,pandas or matplotlid

#note:every python file is a module and import is akeyword and every python file is saved internally with vriable name as
__main__

#modules'''
def greetings (name):
    print("name is",name)
