for i in range(1,11):
    n = int(input(f"entrer un nombre {i} :"))
    if i == 1:
        max = n
        rang =1
    elif n>max:
        max = n
        rang = i
print("Le plus grand nombre est :", max)
print("Rang est :", rang)

#max = int(input("Entrer un nombre :"))
#rang = 1
#for i in range(2, 11):
    #n=int(input(f"Entrer un entier {i}:"))
    #if n > max:
        #max =n
        #rang = i
#print(f"Le plus grand nombre est :{max}")
#print(f"Le rang est :{rang}")