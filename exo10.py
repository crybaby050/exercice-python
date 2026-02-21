M = int(input())
N = int(input())

sommeM = 0
for i in range(1, M):
    if M % i == 0:
        sommeM += i

sommeN = 0
for i in range(1, N):
    if N % i == 0:
        sommeN += i

if sommeM == N and sommeN == M:
    print("Amis")
else:
    print("Non Amis")
