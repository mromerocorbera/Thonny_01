#P002_RO025_cilindre.py

 pi = 3.1416
 
 radi = int(input("radi="))
 altura = int(input("altura="))
 
 print ("Àrea i volum d'un cilindre. Dades en com")
 #volum = pi * radi *altura
 #volum = pi * radi**2 * altura
 volum = pi *pow(radi,2) * altura
 area = (pi* pow(radi,2) * 2* (2 * pi * radi) * altura)
 
 print ("volum = ",volum,"cm3")
 print ("area =",area, "cm2")