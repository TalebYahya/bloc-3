i=1
nombre = int(input("Entrez un nombre : "))
while nombre!=37 :
    
    if nombre <37 :
        print("Trop petit")
    elif nombre>37 :
        print("Trop grand")
    i+=1
    nombre = int(input("Entrez un nombre : "))
    
print(f"Bravo, trouvé en {i} essais")
        
