def prima(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def prima_berikutnya(n):
    n += 1
    while not prima(n):
        n += 1
    return n

def terisi_U(b, k, T, L):
    if k == 0 or k == L - 1:
        return b < T - 1
    return b == T - 1

def terisi_B(b, k, T, L):
    if k == 0:
        return True
    if b == 0 or b == T // 2 or b == T - 1:
        return k < L - 1
    return k == L - 1

def baris_huruf(aturan, b, T, L, terakhir):
    teks = ""
    for k in range(L):
        if aturan(b, k, T, L):
            terakhir = prima_berikutnya(terakhir)
            teks += f"{terakhir:4}"
        else:
            teks += "    "
    return teks, terakhir

N = int(input("N = "))
T = N
L = N - 1
terakhir = 1
for b in range(T):
    kiri, terakhir = baris_huruf(terisi_U, b, T, L, terakhir)
    kanan, terakhir = baris_huruf(terisi_B, b, T, L, terakhir)
    print(kiri + "    " + kanan)
