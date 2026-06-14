"""Each character in a string is stored with its own Unicode (Unicode and ASCII) number.
     That's why strings use more memory than integers."""
a = "h"
b = "H"
print(ord(a))
print(ord(b))

c = "3"
print(ord(c))

#String Indexing alwyas start with 0 to infinity
#   H  e  l  l  o
#   0  1  2  3  4   ← positive
#  -5 -4 -3 -2 -1   ← negative
p = "COLLEGE"
#Positive Indexing last is the starting point - infinity to -1
print(p[0])
print(p[3])
#Negative Indexing
print(p[-1])
print(p[-5])
print(p[6],p[-2])

#String Slicing
"""Syntax: string[start : stop : step]""" 
#
print(p[3:6:1])
print(p[0:7:2]) # same as [::2]
print(p[::2])
print(p[::])
# we have to cout the sapce too
q = "hello how are you"
#how
print(q[5:9:1])
#hello
print(q[0:5])

#type Conversion
t = 15
t = "12"
k = int(t)

print(type(t))
print(type(k))
























