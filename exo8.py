n = int(input("Entrer un nombre :"))
find = False
while True:
    m = int(input("Essayer de trouver :"))
    if m > n:
        print("plus petit")
    elif m < n:
        print("plus grand")
    else:
        print("trouvé")
        find = True
    if(find == True):
        break
