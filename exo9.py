N = int(input("Entrer un nombre"))
tableau = []
for i in range(N):
    tableau.append(int(input()))

maxLong = 1
longCourante = 1
position = 1
debutCourant = 1

for i in range(1, N):
    if tableau[i] > tableau[i - 1]:
        longCourante += 1
    else:
        longCourante = 1
        debutCourant = i + 1
    if longCourante > maxLong:
        maxLong = longCourante
        position = debutCourant

print("Longueur max :",maxLong)
print("Position :",position)
