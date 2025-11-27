#P0012_notamesalta

nota1 = int(input("nota1 = "))
nota2 = int(input("nota2 = "))
nota3 = int(input("nota3 = "))

if nota1 > nota2:
    if nota1 >nota3:
        print(" la nota més alta és nota1 = ", nota1)
        
if nota2 > nota3:
    if nota2 > nota1:
        print(" la nota més alta és nota2 = ", nota2)
        
if nota3 > nota1:
    if nota3 > nota2:
        print("la nota més alta és la nota3 = ", nota3)
        
    