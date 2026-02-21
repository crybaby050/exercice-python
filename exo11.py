def IsPremier(n):
    cpt = 0
    for i in range(1,n+1):
        if n % i == 0:
            cpt = cpt + 1
    if cpt == 2:
        return True
    else :
        return False


n = int(input("Entrer un nombre positif :"))
#while True:
    #if n <= 0:
        #break

nombre = IsPremier(n)

if nombre:
    print(f"{n} est premier")
else:
    print(f"{n} n'est pas premier")