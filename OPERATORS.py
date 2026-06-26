Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#ARTHEMATIC OPERATORS

a=5
b=3
print(a+b)
8
print(a-b)
2
print(a*b)
15
print(a//b)
1
print(a/b)
1.6666666666666667
print(a**b)
125
print(a%b)
2

#ASSIGNMENT OPERATORS
a=3
b=5
print(a+=b)
SyntaxError: invalid syntax
a+b
8
a+=b
a
8
print(a)
8
a-=4
a
4
a*=5
a
20
a//=6
a
3
a/=7
a
0.42857142857142855
a**=8
a
0.0011381138741823
a%=9
a
0.0011381138741823
a+b
5.001138113874182

#comparision
a=5
b=23
a<b
True
a>b
False
b>a
True
b<a
False
a!=b
True
b!=b
False
b!=a
True
a<=b
True
b>=a
True
a>=b
False
b<=a
False
a>=b
False
a==b
False

#LOGICAL OPERATORS

a=3
b=5
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b<=a
True
a<b or b>a
True
a!=b or b<=a
True
a!=b or b==a
True
>>> not true
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> not True
False
>>> not False
True
>>> 
>>> #IDENTIFY OR IDENTITY OPERATORS
>>> a=4
>>> type(a) is int
True
>>> type(a) is not int
False
>>> b=6.7
>>> type(b) is float
True
>>> type(b) is str
False
>>> 
>>> a=5
>>> type(a) is float
False
>>> type(a) is not float
True
>>> b=7.8
>>> type(b) is not float
False
>>> type(b) is float
True
>>> 
>>> #MEMBERSHIP OPERATORS
>>> a=2,3,4,5,6,7,8,9
>>> 8 in a
True
>>> 20 in a
False
>>> 20 is not in a
SyntaxError: invalid syntax
>>> 20 not in a
True
>>> 9 not in a
False
