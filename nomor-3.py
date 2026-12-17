# Tugas 1: Perbandingan Output
# 1. Program salah hanya mencetak 4 baris untuk N = 5 (baris paling atas hilang), seharusnya 5 baris.
# 2. Semua angka yang dicetak bernilai 0, seharusnya deret bilangan prima berurutan mulai dari 2.
# 3. Pada huruf U baris paling bawah (b = 4), sudut kiri bawah dan kanan bawah ikut terisi (4 angka sejajar), seharusnya sudut kiri dan kanan kosong sehingga hanya 2 angka di tengah yang terisi.
# 4. Pada huruf B, baris atap paling atas (b = 0) hilang dan palang tengah huruf B (b = 2) tidak terbentuk (malah terisi di ujung kanan saja).

# Tugas 2: Tabel Penelusuran Kesalahan
# No | Fungsi / baris             | Gejala pada output                         | Penyebab                                                              | Perbaikan
# 1  | prima(n) / while i * i < n | Bilangan kuadrat prima (4, 9, 25) lolos    | Batas loop kurang <= sehingga akar bilangan tidak dicek               | Ubah menjadi while i * i <= n:
# 2  | baris_huruf / prima(...)   | Semua angka yang tercetak adalah 0         | Fungsi prima() mengembalikan bool (True/False), bukan prima berikut   | Buat fungsi prima_berikutnya(n) dan panggil itu
# 3  | terisi_U / return b <= T-1 | Sudut kiri & kanan bawah U ikut terisi     | Kondisi b <= T - 1 bernilai True saat b == T - 1                      | Ubah menjadi return b < T - 1
# 4  | terisi_B / b == T / 2      | Palang tengah B hilang, kanan tengah isi   | T / 2 menghasilkan float (2.5) sehingga tidak pernah sama dengan b    | Ubah menjadi b == T // 2
# 5  | loop utama / range(1, T)   | Baris paling atas (b = 0) hilang           | Perulangan dimulai dari 1 bukan 0                                     | Ubah menjadi for b in range(T):
# 6  | loop utama / kanan, _      | Urutan prima antar huruf tidak menyambung  | Nilai terakhir dari huruf B dibuang dengan _                          | Ubah menjadi kanan, terakhir = baris_huruf(...)

# Tugas 3: Penelusuran Kesalahan yang Mengubah Bentuk Huruf (N = 5, T = 5, L = 4)
# 1. for b in range(1, T): menghilangkan baris b = 0 untuk semua k = 0..3.
#    Pada huruf B, atap atas (b=0, k=0, 1, 2) hilang sehingga B tampak terbuka di atas. Pada huruf U, tinggi berkurang 1 baris.
# 2. terisi_U: pada k == 0 or k == L - 1 mengembalikan b <= T - 1.
#    Saat b = 4 (baris terbawah), sel (b=4, k=0) dan (b=4, k=3) mengevaluasi 4 <= 4 -> True.
#    Akibatnya sudut kiri bawah dan kanan bawah huruf U ikut terisi, membuat dasar U menjadi garis lurus penuh (4 sel), bukan melengkung (hanya k=1, 2).
# 3. terisi_B: kondisi b == T / 2 bernilai b == 2.5 (float).
#    Saat b = 2 (baris tengah), 2 == 2.5 bernilai False, sehingga program turun ke return k == L - 1 (k == 3).
#    Akibatnya sel (b=2, k=1) dan (b=2, k=2) menjadi kosong (palang tengah B hilang) dan sel (b=2, k=3) malah terisi (membentuk dinding kanan lurus).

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
