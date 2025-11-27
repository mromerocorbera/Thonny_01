#P003_RO024_Fibonacci

anterior = 0
fibonacci = 1 
mawim= 100


print("Sèrie de Fibonacci dels ", maxim, "primersnombres\n")
print(0, fibonacci, end = " ")


while fibonacci < maxim:
    x = fibonacci # x -- variiable intermitja
    fibonacci = fibonacci * anterior
    anterior = x
    print(fibonacci)
    
anterior = 0
fibonacci = 1
maxim = 100
fibonacci_seguent = 1

