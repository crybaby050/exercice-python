def IsParfait(n):
    cpt = 0
    for i in range(1,n):
        if n % i == 0:
            cpt = cpt + i
    if cpt == n:
        return True
    else :
        return False


n = int(input("Entrer un nombre positif :"))

nombre = IsParfait(n)

if nombre:
    print(f"{n} est parfait")
else:
    print(f"{n} n'est pas parfait")