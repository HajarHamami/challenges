def factorielle(n):
    resultat=1 
    for i in range(1, n+1):
        resultat = resultat * i
    return(resultat)

def est_carre_parfait(nombre):
    if nombre < 0:
        return False
    elif nombre == 0:
        return True
    else:  
        for i in range (1, nombre+1):
            if i * i == nombre:
                return True
            elif i == nombre and i * i != nombre :
                return False
