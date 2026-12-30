nombre = None
nombre_essais = 0
while nombre != 37 :
    nombre = int(input("Ton nombre : "))
    nombre_essais += 1    
    if nombre < 37:
        print("Trop petit")
    elif nombre > 37:
        print("Trop grand")
print(f"Bravo, trouvé en {nombre_essais} essais")
        
 