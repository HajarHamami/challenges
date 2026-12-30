hauteur = int(input("Hauteur : "))
nombre_d_etoiles = 1
i = 0
while i < hauteur :
    print(((hauteur-1)-i)*" "+"*"*nombre_d_etoiles)
    i += 1
    nombre_d_etoiles += 2