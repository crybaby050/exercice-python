def IsPremier(n):
    cpt = 0
    for i in range(1,n+1):
        if n % i == 0:
            cpt = cpt + 1
    if cpt == 2:
        return True
    else :
        return False

while True :
    N = int(input("Saisir un entier positif :"))
    if N > 0 :
        break

for i in range(1, N+1):
    premier = IsPremier(i)
    if premier:
        print(i)