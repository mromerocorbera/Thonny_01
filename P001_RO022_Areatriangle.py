# P001_RO022_Areatriangle.py
from math import *
#a = 4
a = int(input ("valor d'a = "))
#b = 7
b = int(input ("valor de b = "))
#c = 6
c = int(input ("valor de c = "))

semiperimetre = (a + b + c) / 2
t = semiperimetre
s = sqrt(t*(t-a)*(t-b)*(t-c))

print("t = ",t)
print("s = ", s)
#print(cos(s))
