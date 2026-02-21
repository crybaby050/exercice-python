def IsPremier(n):
    cpt = 0
    for i in range(1,n+1):
        if n % i == 0:
            cpt = cpt + 1
    if cpt == 2:
        return True
    else :
        return False

nbPremier = 0
nbEntier = 0
tabPremier = []

while True :
    n = int(input("Entrer un nombre :"))
    nbEntier = nbEntier + 1
    premier = IsPremier(n)
    if premier :
        nbPremier = nbPremier + 1
        tabPremier.append(n)
    if n == 0:
        break

print(f"Nombre d'entier saisie :{nbEntier}")
print(f"Nombre de nombre premier :{nbPremier}")
print("===========Liste des nombres premier============")
for i in tabPremier:
    print(i)