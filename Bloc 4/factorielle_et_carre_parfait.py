# def factorielle(n):
#     n=int(input("Entrez la valeur de n : "))
#     resultat=1 
#     for i in range(1, n+1):
#         resultat = resultat * i
#     print(resultat)
def est_carre_parfait(nombre):
    nombre=int(input("Entrez le nombre : "))
    i = 1
    while i <= nombre:
        i += 1
        if i*i != nombre:
            print("False")
        else:
            print("True")
est_carre_parfait(25)  