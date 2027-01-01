# Mezopotamya Macerası (Metin Tabanlı Python Oyunu)

Beykoz Üniversitesi Bilişim Güvenliği Teknolojisi bölümü **BLP5111 - Programlama Temelleri ve Algoritma** dersi final projesi kapsamında geliştirilmiş, konsol tabanlı, tur bazlı bir macera, envanter ve savaş oyunudur (**Seçenek E**).

## Özellikler
- **Oyuncu Sistemi:** Can, altın, savaşçı adı, silah envanteri, zırh ve iksir yönetimi.
- **Mağaza Sistemi (Eklenti):**
  - **Muhsin Abi:** Silah satın alma (Excallibur, Savaş Baltası, Gürz, Tek Elli Çelik Kılıç).
  - **Atilla:** Zırh satın alma (Deri Zırh, Zincir Zırh, Plaka Zırh).
  - **Hatice Teyze:** İksir satın alma (Can İksiri, Güç İksiri).
- **Savaş ve Keşif:**
  - **Mağara:** 4 farklı mağara canavarı yenildikten sonra bölüm sonu düşmanı (Dayı) ile karşılaşma.
  - **Orman:** Sonsuz döngüde rastgele orman canavarlarıyla karşılaşma.
  - **Tur Tabanlı Savaş:** Savaş öncesi iksir kullanma; savaş içinde saldırı, iksir kullanma ve kaçma seçenekleri.
- **Kayıt ve Yükleme Sistemi:** `kayit.txt` dosyasına UTF-8 desteğiyle can, altın, silah, zırh, oyuncu adı ve iksir adetlerinin kaydedilmesi ve `[3] Devam Et` seçeneğiyle açılışta geri yüklenmesi.
- **Girdi Doğrulama:** Tüm menü seçimlerinin metin (`str`) olarak kontrol edilmesiyle hatalı tuşlamalarda programın çökmesinin engellenmesi.

## Dosya Yapısı
- `mezopotamya.py` : Oyunun ana Python kaynak kodu.
- `sozde_kod.txt` : Algoritmanın numaralı sözde kodu.
- `akis_semasi.png` : Algoritmanın akış şeması görseli.
- `kayit.txt` : Oyun ilerlemesinin kaydedildiği örnek metin dosyası.
- `README.md` : Proje açıklaması ve kullanım bilgileri.

## Nasıl Çalıştırılır?
Python 3 kurulu bir bilgisayarda terminal üzerinden:
```bash
python mezopotamya.py
