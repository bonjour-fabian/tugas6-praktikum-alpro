def cek_prima(x):
    faktor=0
    prima=True
    for i in range(1, x+1):
        if x % i == 0:
            faktor+=1
    if faktor != 2:
        prima=False
    return prima

def angka_berikutnya(x):
    if x==0:
        return 1
    x+=1
    while not cek_prima(x):
        x+=1
    return x

n=int(input("n = "))
angka=0

for i in range(n):
    for j in range(i+1):
        if j==0 or j==i:
            print("*", end="\t")
        else:
            angka=angka_berikutnya(angka)
            print(angka, end="\t")
    print()

for i in range(1, n+1):
    for s in range(i):
        print("\t", end="")
    for j in range(i, n+1):
        if j==i or j==n:
            print("*", end="\t")
        else:
            angka=angka_berikutnya(angka)
            print(angka, end="\t")
    print()
