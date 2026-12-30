gold = 1000
can = 100
envanter = [
    {"tur": "silah", "ad": "Tahta Kilic", "hasar": 10}
]
ad = 'savasci'
zirh = []   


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
    print(f"""Mezopotamyaya hoş geldin {ad} ben berat köyün boş elemaniyim. Etrafi bilmiyosan biraz etrafi anlatabilirim
Anlatmasi için ->[1]
İstemiyosan -> [2]
    """)
    while True:
        sec = int(input)
        if sec ==1:
            print (f"""Köyün disina cok cikmamaya calis son cikarsanda dikkat et cünkü son zamanlarda cevre köylerden ormanin icinde bazi canavalar olduğu bilgisi geldi
    Onun disinda Silah malzemeleri almak istersen muhsin abiye gidebilirsin biraz huysuz ama Ailesi nesillerdir kilic yapmakta cok iyiler
    zirha ihtiyacin olursa atillaya gidebilirsin. Simdilik bunlari söyleye bilirim ölmemeye dikkat et ve adini sormamistim adin neydi?
    """)
            ad = input("Lütfen savascinizin adini giriniz")
            print(f"Tanistigima tekrardan memnun oldum {ad} bundan sonrasi artik sende ölmemeye dikkat et.")
            return ad
        elif sec==2:
            print("Yolculuğa çikmadan önce kendinize bir ad seçiniz")
            ad = input()
            return ad
        else:
            print("Lütfen doğru bir tuslama yapiniz")

def muhsin_abi(ad, envanter, gold):
    silah_listesi = {
    1: {"ad": "Excallibur", "fiyat": 25000, "hasar": 55},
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
        muhsin = int(input)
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