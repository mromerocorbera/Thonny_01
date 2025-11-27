#P009_RO032_conversio-temps

t = float(input( "valor temperatura = "))
p = int(input(" còdig 1 o 2 = "))

if p == 1:
    c = 5/9 * (t-32)
    print("temperatura en centigrats = ", c)
    
elif p == 2:
    f = 32 + 9 * t/5
    print( "temperatura en farengheits = ", f)
    