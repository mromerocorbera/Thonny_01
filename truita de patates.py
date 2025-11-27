#A1_truita_patates.py
#TRUITA DE PATATES

num_persones = 4


amb_ceba: bool = True
amb_sal: bool = True
    
    
num_ous = 0
num_patates = 0
num_cebes = 0


num_patates = num_persones + 1
num_ous = num_persones + 2

#Anomenem els ingredients
print("Per a fer una truita per a", num_persones, "persones_necessites")
print(num_ous, "ous")
print(num_patates, "patates")


#si volem posar ceba:
if amb_ceba == True :
    num_cebes = 1
    print(num_cebes, "cebes")


#si hi volem posar sal:
if amb_sal == True :
    print("afegeix una micona de sal")
    
    
#comencem a cuinar
print("començem a cuinar")
    
    
#pelem i tallem les patates
comptador = 1
for comptador in range (1, num_patates):
    print("pela i talla la patata", comptador)
    comptador = comptador + 1
    
#escalfa l'oli i fregeix les patates
print("En una paella avoca-hi suficient oli per cobrir les patates")
print("Quan l'oli estigui calent afegeixe-hi les patates")

#Trenca i bat els ous
print("Mentre cuinem les patates trenca i bat els ous")
for comptador in range (1, num_ous):
    print(" -Trenca i posa al bol l'ou", comptador)
    comptador = comptador + 1
    
#Si anem a usar sal, cal afegir-la ara
if amb_sal == True :
    print("Afegeix la sal als ous")
    
#Batre els ous
print("batre els ous")

#Treure les patates de la paella
print("Quan estiguin llestes, treu les patates de la paella i escorre l'oli")

#Si  hi posem ceba, és el moment de preparar-la
if amb_ceba == True :
    print("Talla la ceba. Fregeix-la i quan estigui daurada afegeix-la a la barreja")
    
    #Cuinar la truita
    print("Aboca la barrreja a la paella")
    print(" -Cuina durant 5 minuts")
    print(" -Amb compte, gira-la")
    print(" -Cuina durant 5minuts més")
    
    print("La teva truita està llesta per menjar!DISFRUTA-LA AMB BONA COMPANYIA :)")
    
    
    


    
    
    