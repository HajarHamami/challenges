def prix_course(compteur, heure):
    if compteur < 0 or 23 < heure or heure < 0:
        return("Erreur") 
    elif 20 <= heure or heure < 6:
        return compteur * 1.5
    else :
        return compteur  
assert prix_course(10, 19) ==  10
assert prix_course(10, 20) ==  15.0 
assert prix_course(10, 5) ==  15.0 
print("Tout va bien")
