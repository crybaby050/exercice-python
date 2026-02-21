for i in range(1, 11):
    n = int(input("Entrer un nombre :"))
    if(i == 1):
        max = n
        pmax = i
    else:
        if(n > max):
            max = n
            pmax = i
print("Valeur max: ",max)
print("Position :",pmax)