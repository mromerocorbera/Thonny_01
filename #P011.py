#P011_diagonalr.rectangle

from math import *

costat = int(input("mida costat = "))
base = int(input("mida base = "))
alçada = int(input("mida alçada = "))

d1 = sqrt (pow(base,2) + pow (alçada,2))
d2 = sqrt(pow(costat,2) + pow(base,2))
d3 = sqrt(pow(costat,2) + pow(alçada,2))

if d1 > d2 :
    if d1 > d3 :
        print("la diagonal més llarga és d1 = ", d1)
    
if d2 > d3 :
    if d2 > d1 :
        print("la diagonal més llarga és d2 = ", d2)
    
if d3 > d1 :
    if d3 > d2:
        print("la diagonal més llarga és d3 = ", d3)
    


