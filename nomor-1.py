def bersihkan_komentar(komentar):
    mention=0
    tautan=0
    daftar_tag=" "
    hashtag=""
    teks_awal=""

    for kata in komentar.split():
        if kata.startswith("@") and len(kata)>1:
            mention+=1
        elif kata.startswith("#") and len(kata)>1:
            tag=kata.lower()
            while len(tag)>1 and not tag[-1].isalnum():
                tag=tag[:-1]
            if len(tag)>1 and (" "+tag+" ") not in daftar_tag:
                daftar_tag+=tag+" "
                if hashtag=="":
                    hashtag=tag
                else:
                    hashtag+=", "+tag
        elif kata.startswith("http://") or kata.startswith("https://"):
            tautan+=1
        else:
            awal=""
            inti=kata
            akhir=""
            ada_isi=False
            for h in kata:
                if h.isalnum():
                    ada_isi=True
            if ada_isi:
                while len(inti)>0 and not inti[0].isalnum():
                    awal+=inti[0]
                    inti=inti[1:]
                while len(inti)>0 and not inti[-1].isalnum():
                    akhir=inti[-1]+akhir
                    inti=inti[:-1]

            inti_rapi=""
            i=0
            while i<len(inti):
                j=i
                while j<len(inti) and inti[j].lower()==inti[i].lower() and inti[i].isalpha():
                    j+=1
                if j-i>=3:
                    inti_rapi+=inti[i]
                    i=j
                else:
                    inti_rapi+=inti[i]
                    i+=1
            inti=inti_rapi

            kecil=inti.lower()
            if kecil=="bgt":
                inti="banget"
            elif kecil=="gk" or kecil=="gak":
                inti="tidak"
            elif kecil=="dtg":
                inti="datang"
            elif kecil=="yg":
                inti="yang"
            elif kecil=="dgn":
                inti="dengan"

            kata_baru=awal+inti+akhir
            if teks_awal=="":
                teks_awal=kata_baru
            else:
                teks_awal+=" "+kata_baru

    if hashtag=="":
        hashtag="-"

    tanda=".,!?;:"
    teks_tanda=""
    sebelum_tanda=False
    for h in teks_awal:
        if h in tanda:
            if not sebelum_tanda:
                teks_tanda+=h
                sebelum_tanda=True
        else:
            teks_tanda+=h
            sebelum_tanda=False

    teks_bersih=""
    kapital=True
    for h in teks_tanda:
        if kapital and h.isalpha():
            teks_bersih+=h.upper()
            kapital=False
        else:
            teks_bersih+=h
            if h in ".!?":
                kapital=True
            elif h.isalnum():
                kapital=False

    print(f"Jumlah Mention : {mention}")
    print(f"Jumlah Tautan : {tautan}")
    print(f"Hashtag Unik : {hashtag}")
    print(f"Teks Bersih : {teks_bersih}")

komentar1 = "@ub_official @humas_ub!! Acaranya seruuuu bgttt... gk nyesel dtg ke Malang!! Cek dokumentasi di https://ub.ac.id/wisuda #WisudaUB #UB2026 #wisudaub!"
bersihkan_komentar(komentar1)

print()

komentar2 = "gk nyangka acaranya keren bgt?! sukses terus buat @mahasiswa_ub dgn karya yg luar biasa, maaf baru komen @ panitia #KampusBiru"
bersihkan_komentar(komentar2)
