prix_au_compteur = float(input("Prix au compteur : "))
heure = float(input("Heure (0 à 23) : "))
if prix_au_compteur < 0 or 23 < heure or heure < 0:
    print("Erreur") 
elif 20 <= heure or heure < 6:
    print (f"À payer : {prix_au_compteur * 1.5} DH")
else :
    print (f"À payer : {prix_au_compteur} DH")
