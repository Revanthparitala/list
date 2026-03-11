Python 3.12.3 (tags/v3.12.3:f6650f9, Apr  9 2024, 14:05:25) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#list[]
4
a=[3,5.6,"python",6+9j,True,False]
print(a)
[3, 5.6, 'python', (6+9j), True, False]
type(a)
<class 'list'>
b=9
type(b)
<class 'int'>
c=[9]
type(c)
<class 'list'>
a=["python","ds","ml","ai"]
a.append("c")
a
['python', 'ds', 'ml', 'ai', 'c']
a.append("c++","java")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    a.append("c++","java")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["c++","java"])
a
['python', 'ds', 'ml', 'ai', 'c', ['c++', 'java']]
a=["html","css"]
a.extend(["python","java"])
a
['html', 'css', 'python', 'java']
#insert
a
['html', 'css', 'python', 'java']
a.insert(1,"ds")
a
['html', 'ds', 'css', 'python', 'java']
a.insert(4,"c")
a
['html', 'ds', 'css', 'python', 'c', 'java']
a=["apple","grapes","banana","mango"]
a.index("grapes")
1
>>> a.copy()
['apple', 'grapes', 'banana', 'mango']
>>> b=a.copy()
>>> b
['apple', 'grapes', 'banana', 'mango']
>>> a.clear()
>>> a
[]
>>> b=[]
>>> b.append("c")
>>> b
['c']
>>> b.extend(["hi","hello"])
>>> b
['c', 'hi', 'hello']
>>> #pop()

>>> a=["hi","hello","how","are","you"]
>>> a.pop()
'you'
>>> 
>>> a
['hi', 'hello', 'how', 'are']
>>> a.pop(3)
'are'
>>> a
['hi', 'hello', 'how']
>>> a=["java","ml","c","ai","ds"]
>>> a.sort()
>>> a
['ai', 'c', 'ds', 'java', 'ml']
>>> b=[9,3,4,5,6,7,8,9,25,11,21]
>>> b.sort()
>>> b
[3, 4, 5, 6, 7, 8, 9, 9, 11, 21, 25]
>>> #reverse
>>> a=["white","black","red"]
>>> a.reverse()
>>> a
['red', 'black', 'white']
>>> b=[4,5,6,7,8,9]
>>> b.reverse()
>>> b
[9, 8, 7, 6, 5, 4]
>>> #remove
>>> a=["css","java","pyhton"]
>>> a.remove("java")
>>> a
['css', 'pyhton']
>>> a=["mango","kiwi","dragon"]
>>> len(a)
3
>>> a="mango"
>>> len(a)
5
>>> c=["mango"]
>>> len(c)
1
>>> c.count("mango")
1
