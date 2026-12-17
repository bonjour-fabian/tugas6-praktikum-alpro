def fib(n):
    if n==1 or n==2:
        return 1
    return fib(n-1)+fib(n-2)

def cek_komposit(x):
    if x<4:
        return False
    faktor=0
    for i in range(1, x+1):
        if x % i == 0:
            faktor+=1
    return faktor>2

def fpb(a, b):
    if b==0:
        return a
    return fpb(b, a % b)

n=int(input("n = "))

if n<3 or n>10:
    print("Input tidak valid")
else:
    teks_fib=""
    teks_komp=""
    teks_pecahan=""
    komp=3
    tot_atas=0
    tot_bawah=1
    max_atas=-1
    max_bawah=1
    max_indeks=1
    pos=0
    neg=0

    for i in range(1, n+1):
        f=fib(i)
        komp+=1
        while not cek_komposit(komp):
            komp+=1

        if i==1:
            teks_fib+=f"{f}"
            teks_komp+=f"{komp}"
        else:
            teks_fib+=f", {f}"
            teks_komp+=f", {komp}"

        atas=f
        if i % 3 == 0:
            atas+=komp
        bawah=komp

        if i % 2 != 0:
            tanda=1
            pos+=1
            if i==1:
                teks_pecahan+=f"{atas}/{bawah}"
            else:
                teks_pecahan+=f" + {atas}/{bawah}"
        else:
            tanda=-1
            neg+=1
            teks_pecahan+=f" - {atas}/{bawah}"

        tot_atas=tot_atas*bawah+(tanda*atas)*tot_bawah
        tot_bawah=tot_bawah*bawah
        g=fpb(abs(tot_atas), tot_bawah)
        tot_atas//=g
        tot_bawah//=g

        if atas*max_bawah > max_atas*bawah:
            max_atas=atas
            max_bawah=bawah
            max_indeks=i

    if tot_bawah==1:
        hasil_jumlah=f"{tot_atas}"
    else:
        hasil_jumlah=f"{tot_atas}/{tot_bawah}"

    print(f"Deret Fibonacci : {teks_fib}")
    print(f"Deret Bilangan Komposit : {teks_komp}")
    print()
    print(f"Deret Pecahan: {teks_pecahan}")
    print()
    print(f"Hasil Penjumlahan : {hasil_jumlah}")
    print(f"Suku dengan Nilai Absolut Terbesar : Suku ke-{max_indeks}")
    print(f"Jumlah suku positif : {pos}")
    print(f"Jumlah suku negatif : {neg}")
