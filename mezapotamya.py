gold = 1000
can = 100
envanter = [
    {"ad": "Tahta Kilic", "hasar": 10}
]
ad = 'savasci'
zirh = []
iksir = [
    {"adet": 0, "ad": "Can Iksiri", "can_yenileme": 50, "fiyat": 500},
    {"adet": 0, "ad": "Guc Iksiri", "hasar_artisi": 20, "fiyat": 500},
]

def anamenu():
    while True:
        print("""
Yeni Oyun->[1]
Cikis->[2]
        """)
        sec = int(input())
        if sec == 1:
            print("Yeni biri daha... Bakalim bu ne kadar dayanabilecek")
            break
        elif sec == 2:
            exit()
        else:
            print("Dogru tuslama yapiniz")

def ilk_sec(ad):
    print(f"""???: Mezopotamyaya hoş geldin {ad} ben berat köyün boş elemaniyim. Etrafi bilmiyosan biraz etrafi anlatabilirim
Anlatmasi için ->[1]
İstemiyosan -> [2]
    """)
    while True:
        sec = int(input())
        if sec ==1:
            print (f"""Berat: Köyün disina cok cikmamaya caliscikarsanda dikkat et cünkü son zamanlarda cevre köylerden ormanin icinde bazi canavalar olduğu bilgisi geldi
    Onun disinda Silah malzemeleri almak istersen muhsin abiye gidebilirsin biraz huysuz ama Ailesi nesillerdir kilic yapmakta cok iyiler
    zirha ihtiyacin olursa atillaya gidebilirsin. Bide iksir almak istersen Hatice teyzeye gidebilirsin Simdilik bunlari söyleye bilirim ölmemeye dikkat et
    Bide adini sormamistim adin neydi?
    """)
            ad = input("Lütfen savascinizin adini giriniz: ")
            print(f"Tanistigima tekrardan memnun oldum {ad} bundan sonrasi artik sende ölmemeye dikkat et.")
            return ad
        elif sec==2:
            print("Yolculuğa çikmadan önce kendinize bir ad seçiniz")
            ad = input()
            return ad
        else:
            print("Lütfen doğru bir tuslama yapiniz")
#İLK KISIM BİTİŞ
def muhsin_abi(ad, envanter, gold):
    silah_listesi = {
    1: {"ad": "Excallibur", "fiyat": 25000, "hasar": 100},
    2: {"ad": "Savas Baltasi", "fiyat": 10000, "hasar": 35},
    3: {"ad": "Gürz", "fiyat": 8000, "hasar": 28},
    4: {"ad": "Tek elli Celik Kilic", "fiyat": 6000, "hasar": 22},
}
    print(f"Dükkanima hos geldin {ad} köye yeni bir savasci geldi diyolardi o sen olmasin. Berat beni zaten tanitmistir ben sana direkt silahlarimi gösteriyim")
    print(silah_listesi)
    while True:
        print("""
    Silah almak istiyosan->[1]
    Cikmak istiyosan->[2]
    """)
        muhsin = int(input())
        if muhsin == 1:
            al = int(input("Almak istediğiniz silahi giriniz: "))
            if al == 1:
                fiyat = silah_listesi[1]["fiyat"]
                isim = silah_listesi[1]["ad"]
                hasar = silah_listesi[1]["hasar"]
                if gold >= fiyat:
                    gold -= fiyat
                    envanter.clear()
                    envanter.append({"ad": isim, "hasar": hasar})
                    print(f"Satin alim başarili ({isim} - Hasar: {hasar})")
                else:
                        print("Altinin yetersiz")
            elif al == 2:
                fiyat = silah_listesi[2]["fiyat"]
                isim = silah_listesi[2]["ad"]
                hasar = silah_listesi[2]["hasar"]
                if gold >= fiyat:
                    gold -= fiyat
                    envanter.clear()
                    envanter.append({"ad": isim, "hasar": hasar})
                    print(f"Satin alim başarili ({isim} - Hasar: {hasar})")
                else:
                    print("Altinin yetersiz")
            elif al == 3:
                fiyat = silah_listesi[3]["fiyat"]
                isim = silah_listesi[3]["ad"]
                hasar = silah_listesi[3]["hasar"]
                if gold >= fiyat:
                    gold -= fiyat
                    envanter.clear()
                    envanter.append({"ad": isim, "hasar": hasar})
                    print(f"Satin alim başarili ({isim} - Hasar: {hasar})")
                else:
                    print("Altinin yetersiz")
            elif al == 4:
                fiyat = silah_listesi[4]["fiyat"]
                isim = silah_listesi[4]["ad"]
                hasar = silah_listesi[4]["hasar"]
                if gold >= fiyat:
                    gold -= fiyat
                    envanter.clear()
                    envanter.append({"ad": isim, "hasar": hasar})
                    print(f"Satin alim başarili ({isim} - Hasar: {hasar})")
                else:
                    print("Altinin yetersiz")

        elif muhsin ==2:
            print("Dükkandan çiktin")
            return gold, envanter
        else:
            print("Lütfen Doğru tuşa basiniz")
#MUHSİN ABİ FONKSİYON BİTİŞ
def Atilla(ad, gold, zirh):
    zirh_listesi = {
    1: {"ad": "Deri Zirh", "fiyat": 2000, "savunma": 10},
    2: {"ad": "Zincir Zirh", "fiyat": 5000, "savunma": 22},
    3: {"ad": "Plaka Zirh", "fiyat": 8000, "savunma": 35},
}
    print(f"Merhaba {ad} zirhlara bakmak icin geldin sanirim bisi almak istersen söylemen yeter")
    print(zirh_listesi)
    while True:
        print("""
    Zirh almak istiyorsan -> [1]
    Cikmak istiyorsan -> [2]
    """)
        atilla_sec = int(input())
        if atilla_sec == 1:
            al = int(input("Almak istediğiniz zırhı giriniz: "))
            if al == 1:
                fiyat = zirh_listesi[1]["fiyat"]
                isim = zirh_listesi[1]["ad"]
                savunma = zirh_listesi[1]["savunma"]
                if gold >= fiyat:
                    gold -= fiyat
                    zirh.clear()
                    zirh.append({"ad": isim, "savunma": savunma})
                    print(f"Satin alim başarili ({isim} - Savunma: {savunma})")
                else:
                    print("Altinin yetersiz")
            elif al == 2:
                fiyat = zirh_listesi[2]["fiyat"]
                isim = zirh_listesi[2]["ad"]
                savunma = zirh_listesi[2]["savunma"]
                if gold >= fiyat:
                    gold -= fiyat
                    zirh.clear()
                    zirh.append({"ad": isim, "savunma": savunma})
                    print(f"Satin alim başarili ({isim} - Savunma: {savunma})")
                else:
                    print("Altinin yetersiz")
            elif al == 3:
                fiyat = zirh_listesi[3]["fiyat"]
                isim = zirh_listesi[3]["ad"]
                savunma = zirh_listesi[3]["savunma"]
                if gold >= fiyat:
                    gold -= fiyat
                    zirh.clear()
                    zirh.append({"ad": isim, "savunma": savunma})
                    print(f"Satin alim başarili ({isim} - Savunma: {savunma})")
                else:
                    print("Altinin yetersiz")
            else:
                print("Doğru tuşlama yapiniz")
        elif atilla_sec == 2:
            return gold, zirh
        else:
            print("Sistem: Engellemisin düzgün tuşa bassana")
#ATİLLA FONKSİYONU BİTİŞ
def Hatice_teyze(ad, iksir, gold):
    print(f"Hoş geldin {ad} guzum, iksirlerim taze çikti. Ne istersin?")
    print("""
1 -> Can Iksiri (+50 Can) - 500 Gold
2 -> Guc Iksiri (+20 Hasar) - 500 Gold
(Not: İksirler sadece anlik savaş içinde geçerliliğini korur)
""")
    while True:
        print("""
İksir almak istiyorsan -> [1]
Çikmak istiyorsan -> [2]
""")
        secim = int(input())

        if secim == 1:
            al = int(input("Almak istediğin iksiri seç (1 veya 2): "))
            if al == 1 or al == 2:
                secilen_iksir = iksir[al - 1]
                fiyat = secilen_iksir["fiyat"]

                if gold >= fiyat:
                    gold -= fiyat
                    secilen_iksir["adet"] += 1
                    print(
                        f"Satin alim başarili! {secilen_iksir['ad']} eklendi "
                        f"(Toplam Adet: {secilen_iksir['adet']}, Kalan Gold: {gold})"
                    )
                else:
                    print("Altinin yetersiz guzum.")
            else:
                print("Hatice teyze: Doğru tuşlama yap guzum.")

        elif secim == 2:
            print("Hatice Teyze'nin yanindan ayrildin.")
            return gold, iksir

        else:
            print("Hatice teyze: Doğru tuşa bas guzum.")
#HATİCE TEYZE FONKSİYONU BİTİŞ
def orman(zirh, envanter, can, gold):
    import random
    canavarlar = {
    1: {"ad": "Slime", "yer": "magara", "can": 25, "hasar": 5, "gold": 400},
    2: {"ad": "Orumcek", "yer": "magara", "can": 50, "hasar": 10, "gold": 1000},
    3: {"ad": "Magara Yarasasi", "yer": "magara", "can": 35, "hasar": 8, "gold": 650},
    4: {"ad": "Dayi", "yer": "magara", "can": 200, "hasar": 50, "gold": 10000},
    5: {"ad": "Goblin", "yer": "orman", "can": 40, "hasar": 10, "gold": 1000},
    6: {"ad": "Kabadayi Goblin", "yer": "orman", "can": 60, "hasar": 15, "gold": 2000},
    7: {"ad": "Vahsi Kurt", "yer": "orman", "can": 55, "hasar": 12, "gold": 1300},
    8: {"ad": "Orman Ayisi", "yer": "orman", "can": 95, "hasar": 20, "gold": 3000},
    9: {"ad": "Kayacil", "yer": "magara", "can": 120, "hasar": 20, "gold":4000}
}
    magara_canavlari = [canavarlar[1], canavarlar[2], canavarlar[3], canavarlar[9]]
    orman_canavarlari = [canavarlar[5], canavarlar[6], canavarlar[7], canavarlar[8]]

    print(f"""Ormana girdin karanlik ve sonu gözükmüyor önünde 2 yol var hangisine gidiceksin bide dikkat et mağaranin derinliklerinde 
    dayi diye biri var insanlardan çok hoşlanmiyor son giden kişi...
Magaraya git ->[1]    
Ormanin icinde ilerle ->[2]
Köye geri dön->[3]    
    """)
    sec = int(input())
    if sec == 1:
        kalan = 3
        print("Magaraya girdin örümcek ,slime ve kaya sesleri geliyor")
        while True:
            if kalan != 0:
                if not magara_canavlari:
                    magara_canavlari = [canavarlar[1], canavarlar[2], canavarlar[3], canavarlar[9]]
                secilen = random.choice(magara_canavlari)
                magara_secilen = secilen.copy()
                magara_canavlari.remove(secilen)
                print(f"Dayinin bölgesine girebilmek icin {kalan} canavar kesmen lazim")
                print(f"""Karsina bir {magara_secilen['ad']} cikti nabicaksin
                Savasmak icin->[1]
                Kacmak icin->[2]
                """)
                saldiri_sec = int(input())

                if saldiri_sec == 1:
                    if envanter:
                        anlik_hasar = envanter[0]["hasar"]
                    else:
                        anlik_hasar = 10

                    if zirh:
                        savunma = zirh[0]["savunma"]
                    else:
                        savunma = 0

                    # savas öncesi iksir sorusu
                    print(f"""Savasa baslamadan önce iksir kullanmak ister misin?
Can iksiri (Adet: {iksir[0]['adet']}) -> [1]
Guc iksiri (Adet: {iksir[1]['adet']}) -> [2]
Kullanmadan basla -> [3]
""")
                    baslangic_iksir = int(input())
                    if baslangic_iksir == 1:
                        if iksir[0]["adet"] > 0:
                            iksir[0]["adet"] -= 1
                            can = min(100, can + iksir[0]["can_yenileme"])
                            print(f"Can Iksiri icildi! Güncel Can: {can} (Kalan: {iksir[0]['adet']})")
                        else:
                            print("Elinde Can Iksiri yok.")
                    elif baslangic_iksir == 2:
                        if iksir[1]["adet"] > 0:
                            iksir[1]["adet"] -= 1
                            anlik_hasar += iksir[1]["hasar_artisi"]
                            print(f"Guc Iksiri icildi! Savas hasari: {anlik_hasar} (Kalan: {iksir[1]['adet']})")
                        else:
                            print("Elinde Guc Iksiri yok.")

                    while can > 0 and magara_secilen["can"] > 0:
                        print(f"""
Senin Canin: {can} | {magara_secilen['ad']} Cani: {magara_secilen['can']}
Saldiri -> [1]
Iksir kullan -> [2]
""")
                        tur_sec = int(input())

                        if tur_sec == 1:
                            magara_secilen["can"] -= anlik_hasar
                            print(f"{anlik_hasar} hasar vurdun! {magara_secilen['ad']} cani: {max(0, magara_secilen['can'])}")

                            if magara_secilen["can"] > 0:
                                alinan_hasar = max(0, magara_secilen["hasar"] - savunma)
                                can -= alinan_hasar
                                print(f"{magara_secilen['ad']} sana {alinan_hasar} hasar vurdu! Canin: {can}")

                                if can <= 0:
                                    print("Canin tükendi... Oyun bitti!")
                                    exit()

                        elif tur_sec == 2:
                            print(f"""Hangi iksiri iceceksin?
Can iksiri (Adet: {iksir[0]['adet']}) -> [1]
Guc iksiri (Adet: {iksir[1]['adet']}) -> [2]
Iptal -> [3]
""")
                            iksir_sec = int(input())
                            if iksir_sec == 1 and iksir[0]["adet"] > 0:
                                iksir[0]["adet"] -= 1
                                can = min(100, can + iksir[0]["can_yenileme"])
                                print(f"Can Iksiri kullanildi Canin: {can}")
                            elif iksir_sec == 2 and iksir[1]["adet"] > 0:
                                iksir[1]["adet"] -= 1
                                anlik_hasar += iksir[1]["hasar_artisi"]
                                print(f"Guc Iksiri kullanildi Anlik Hasar: {anlik_hasar}")
                            else:
                                print("Iksir kullanilmadi veya elinde yok.")
                        else:
                            print("Lütfen dogru tuslama yapiniz.")

                    if magara_secilen["can"] <= 0:
                        gold += magara_secilen["gold"]
                        kalan -= 1
                        print(f"{magara_secilen['ad']} kesildi! +{magara_secilen['gold']} Gold kazandin. Kalan: {kalan}")

                elif saldiri_sec == 2:
                    print("Canavardan kactin")
                    return zirh, envanter, can, gold
                else:
                    print("Dogru tuslama yapiniz.")
            else:
                print("Dayinin bölgesine girdin ortam sogumaya basladi")
                dayi = canavarlar[4].copy()
                if envanter:
                    anlik_hasar = envanter[0]["hasar"]
                else:
                    anlik_hasar = 10

                if zirh:
                    savunma = zirh[0]["savunma"]
                else:
                    savunma = 0

                print(f"Dayi karsina dikildi! (Can: {dayi['can']}, Hasar: {dayi['hasar']})")

                while can > 0 and dayi["can"] > 0:
                    print(f"""
Senin Canin: {can} | {dayi['ad']} Cani {dayi['can']}
Saldiri -> [1]
Iksir kullan -> [2]
""")
                    tur_sec = int(input())

                    if tur_sec == 1:
                        dayi["can"] -= anlik_hasar
                        print(f"{anlik_hasar} hasar vurdun! {dayi['ad']} cani: {max(0, dayi['can'])}")

                        if dayi["can"] > 0:
                            alinan_hasar = max(0, dayi["hasar"] - savunma)
                            can -= alinan_hasar
                            print(f"{dayi['ad']} sana {alinan_hasar} hasar vurdu! Canin: {can}")

                            if can <= 0:
                                print("Dayi seni yere serdi... Oyun bitti!")
                                exit()

                    elif tur_sec == 2:
                        print(f"""Hangi iksiri iceceksin?
Can iksiri (Adet: {iksir[0]['adet']}) -> [1]
Guc iksiri (Adet: {iksir[1]['adet']}) -> [2]
Iptal -> [3]
""")
                        iksir_sec = int(input())
                        if iksir_sec == 1 and iksir[0]["adet"] > 0:
                            iksir[0]["adet"] -= 1
                            can = min(100, can + iksir[0]["can_yenileme"])
                            print(f"Can Iksiri kullanildi Canin: {can}")
                        elif iksir_sec == 2 and iksir[1]["adet"] > 0:
                            iksir[1]["adet"] -= 1
                            anlik_hasar += iksir[1]["hasar_artisi"]
                            print(f"Guc Iksiri kullanildi Anlik Hasar: {anlik_hasar}")
                        else:
                            print("Iksir kullanilmadi veya elinde yok.")
                    else:
                        print("Lütfen dogru tuslama yapiniz.")

                if dayi["can"] <= 0:
                    gold += dayi["gold"]
                    print(f"Helal olsun {ad}! Dayi'yi yendin ve +{dayi['gold']} Gold kazandin!")
                    return zirh, envanter, can, gold


#ORMAN KISMININ BİTİŞİ
anamenu()
ad = ilk_sec(ad)
while True:
    print(f"""Şimdi nabicaksin {ad}
    Muhsin abiye git->[1]
    Atillaya git->[2]
    Hatice Teyzeye git->[3]
    Ormana git->[4]
    """)

    git = int(input())
    if git ==1:     
        gold, envanter = muhsin_abi(ad, envanter, gold)
    elif git ==2:
        gold, zirh = Atilla(ad, gold, zirh)
    elif git ==3:
        gold, iksir = Hatice_teyze(ad, iksir, gold)
    elif git ==4:
        zirh, envanter, can, gold = orman(zirh, envanter, can, gold)