def calculation(a, b):
    a = int(input("Entrez la valeur de a : " ))
    b = int(input("Entrez la valeur de b : " ))
    return a+b , a-b
somme, difference = calculation(12, 5)
print (f"({somme}, {difference})")
assert calculation(12, 5) == (17, 7)
assert calculation(5, 12) == (17, -7)
