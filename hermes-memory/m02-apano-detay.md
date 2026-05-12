# M02 A-Pano / Kaldırım Panosu — Detaylı İnceleme

> Tarih: 2026-05-10
> Kaynak: BOM Excel (Sheet1: 682 ürün)
> Ürün: SWSD, SWRD, APRD, APSD ve diğer A-Pano tipleri

---

## 1. M02 ÜRÜN AİLESİ GENEL BAKIŞ

**Toplam Ürün:** 682 çeşit

### Alt Kategoriler

| Kod | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| SWSD | Swing Double — salıncaklı çift taraflı | 167 |
| SWRD | Swing Rondo — yuvarlak köşe | 20 |
| APRD | A-Pano Rondo — yuvarlak profil | 208 |
| APSD | A-Pano Sac Zemin | + çeşitli |
| AABS | Antique A-Pano Sac Zemin + Mıknatıs | 3 |
| AABW | Antique A-Pano Yazı Tahtası | 5 |
| AAPF | Antique A-Pano Çerçeveli | 4 |
| Diğer | Özel projeler, CITY, AHS | 275 |

---

## 2. SWSD — SWING DOUBLE (Ana Ürün)

### 2.1 SWSD Kodlama Mantığı

```
M02 SWSD [MODEL] [KALINLIK] [EBAT] [KORUMA] [RENK] [EK]
```

**Örnekler:**
```
M02 SWSD 35 060084 WP R9005
     ↓    ↓   ↓       ↓   ↓
  Model Kalınlık Ebat  WP  Renk

M02 SWSD STORMDUO 35 A1 WP R9005
     ↓           ↓   ↓   ↓   ↓
   Model Kalınlık Ebat WP  Renk
```

### 2.2 Kalınlık Seçenekleri

| Kalınlık | Kullanım | Gövde Profil |
|----------|----------|--------------|
| 25mm | İnce gövde, hafif | İnce sac |
| 35mm | Standart | 35mm L lama |
| 46mm | Ağır, büyük ebat | 46mm L lama |

### 2.3 Standart Ebatlar

| Kod | mm (G×Y) | Açıklama |
|-----|-----------|----------|
| 042060 | 420×600 | A2 |
| 050070 | 500×700 | B2 |
| 060084 | 594×841 | A1 |
| 070100 | 700×1000 | B1 |
| 060170 | 600×1700 | Özel (竖向) |

### 2.4 Model Tipleri

| Model | Açıklama | Özellik |
|-------|----------|---------|
| (boş) | Standart SWSD | Temel model |
| STORMDUO | Storm Duo | Çift taraflı ağır |
| CITY | City Sign | Şehir içi tabel |
| ECO | Ekonomik | Budget versiyon |
| HA | Hareketli Alınlık | Ayarlanabilir alınlık |

### 2.5 Koruma Kodları

| Kod | Açıklama | Zorunlu Malzeme |
|-----|----------|-----------------|
| WP | WaterProof | Su geçirmez conta |
| (boş) | İç mekan | Standart |

### 2.6 Renk Kodları

| Kod | Renk | Boya Tipi |
|-----|------|-----------|
| R9005 | Siyah | Toz boya |
| R9006 | Gri | Toz boya (Texture) |
| R3020 | Kırmızı | Toz boya |
| R7031 | Gri | Toz boya |
| HAM | Ham | Boyasız |
| ELOX | Eloksal | Doğal gümüş |

---

## 3. BOM MALZEME DETAYLARI

### 3.1 SWSD 35 A1 WP — Standart BOM

**Ürün:** `M02 SWSD 35 060084 WP R9005`
**Açıklama:** SWING SU DEPOLU GÖNYE 35 lik A1 SU GEÇİRMEZ RAL9005 KOMPLE

**Malzeme Listesi:**

| # | Malzeme | Miktar | Birim € | Toplam € | Kategori |
|---|---------|--------|---------|----------|----------|
| 1 | L LAMA SWING 35 LİK (A1-B1) RAL9005 SİYAH | 2 | 2.87 | 5.75€ | PROFIL |
| 2 | ALT PROFİL 35 LİK SU DEPOLU SWING ÇİFT TARAFLI 615 | 3.4 | 1.77 | 6.00€ | PROFIL |
| 3 | ÜST KAPAK 35 LİK 6100mm/RAL9005 SİYAH MAT | 6.8 | 0.78 | 5.30€ | PROFIL |
| 4 | SU DEPOSU PLASTİK KÜÇÜK (A0 ALTI) SİYAH (28LT) | 1 | 8.06 | 8.06€ | TABAN |
| 5 | KUTU KÜCÜK SU DEPOSU KUTUSU (750x150x560)mm | 1 | 0.85 | 0.85€ | TABAN |
| 6 | YAY SWING CEKME KISA 8x10 SARIM /SİYAH | 2 | 1.62 | 3.25€ | MEKANIZMA |
| 7 | SWING YAY AGZI KAPAMA PLASTIK SİYAH (M12) | 4 | 0.39 | 1.54€ | MEKANIZMA |
| 8 | YAY (AD) 35-38 lik 32,3x38mm PASLANMAZ | 28 | 0.009 | 0.26€ | MEKANIZMA |
| 9 | BANT EPDM 13mm-K:2mm 25MT PE SİYAH | 0.4 | 2.50 | 1.00€ | CONTA |
| 10 | PET UV ISI DAYANIMLI 0.5mm/900x1300mm | 1 | 2.39 | 2.39€ | ÖN KORUMA |
| 11 | PP OLUKLU S-LİNE 2.8mm 1560x3050mm/GRİ | 0.2 | 8.73 | 1.75€ | ARKALIK |
| 12 | POSET TORBA B1 85x120cm | 1 | 0.17 | 0.17€ | PAKET |
| 13 | KÖŞEBENT 25 LİK (VİDALI)/GLV KAPLAMALI | 8 | 0.075 | 0.60€ | BAGLANTI |
| 14 | PERÇİN POP 4x20/ÇİNKO B | 6 | 0.02 | 0.12€ | BAGLANTI |
| 15 | CİVATA AKB M12x25/ÇİNKO BEYAZ | 2 | 0.01 | 0.02€ | BAGLANTI |
| 16 | RONDELA TIRTILLI M12/ÇİNKO BEYAZ | 2 | 0.01 | 0.02€ | BAGLANTI |
| 17 | MONTAJ SET SWING KÜÇÜK SU DEPOLU | 1 | 1.11 | 1.11€ | MONTAJ |
| 18 | KUTU 35 LIK SWING SU DEPOLU A1 WP/ÜST KAPAK | 1 | 0.51 | 0.51€ | PAKET |
| 19 | KUTU 35 LIK SWING SU DEPOLU A1 WP/ALT KAPAK | 1 | 0.47 | 0.47€ | PAKET |

---

## 4. MALZEME KATEGORİLERİ VE AÇIKLAMALAR

### 4.1 PROFIL GRUBU

| Malzeme | Fonksiyon | Önem |
|---------|-----------|------|
| L LAMA | Ayak profili (dikey) | Yük taşıyıcı |
| ALT PROFİL | Alt profil (yatay) | Taban bağlantısı |
| ÜST KAPAK | Üst kenar koruması | Bitiş profili |

**L Lama Detayı:**
- SWSD 35: 2 adet (sol+sağ ayak)
- 35mm kalınlık
- RAL9005 = siyah toz boya
- ~2.87€/adet (A1-B1 arası boy)

### 4.2 TABAN GRUBU

| Malzeme | Fonksiyon | Kapasite |
|---------|-----------|----------|
| SU DEPOSU PLASTIK | Ağırlık için su | 28LT |
| KUTU SU DEPOSU | Depo kabı | Karton |

**Su Deposu Detayı:**
- 28LT kapasite
- Plastik gri veya siyah
- Ağırlık: ~8kg su ile
- A1 ebat için standart

### 4.3 MEKANİZMA GRUBU

| Malzeme | Adet | Birim Fiyat | Toplam |
|---------|------|-------------|--------|
| YAY CEKME KISA | 2 | 1.62€ | 3.25€ |
| YAY AGZI KAPAMA | 4 | 0.39€ | 1.54€ |
| YAY (AD) 35-38 | 28 | 0.009€ | 0.26€ |

**Yay Sistemi:**
```
        [YAY CEKME KISA]
              ↑
    ┌─────────┼─────────┐
    │         │         │
  [YAY]   [YAY]   [YAY]  (x14 set = 28 yay)
    │         │         │
    └─────────┴─────────┘
```

### 4.4 CONTA GRUBU

| Malzeme | Özellik | Kullanım |
|---------|---------|----------|
| BANT EPDM | 13mm genişlik, 2mm kalınlık | Su geçirmezlik |
| 25mt rulo | ~0.4m² kullanım | 1 ürün için |

**EPDM Conta:** 
- Kauçuk esaslı
- UV dayanımlı
- Dış mekan dayanımı

### 4.5 ÖN KORUMA

| Malzeme | Kalınlık | m² Fiyat |
|---------|----------|----------|
| PET UV | 0.5mm | ~2.39€ |
| PET UV Mat-Parlak | 0.5mm | ~2.39€ |

### 4.6 ARKALIK

| Malzeme | Özellik | m² Fiyat |
|---------|---------|----------|
| PP OLUKLU S-LİNE | 2.8mm, 700gr/m² | ~43.67€ |
| PP OLUKLU | Standart | ~8.73€ |

---

## 5. SWSD vs SWRD FARKI

### SWSD (Gönye - 90° Köşe)
```
    ┌─────────────┐
    │             │
    │    A1       │
    │             │
────┘             └────
   L LAMA         L LAMA
```

**Özellikler:**
- Köşe: 90° gonye kesim
- L lama: Düz kesim
- Daha keskin görünüm
- Standart montaj

### SWRD (Rondo - Yuvarlak Köşe)
```
    ╭─────────────╮
    │             │
    │    A1       │
    │             │
───╯             ╰───
   RONDO          RONDO
```

**Özellikler:**
- Köşe: Rondo profilli
- Yuvarlak kenar
- Daha güvenli (sivri kenar yok)
- Premium görünüm

---

## 6. MODEL VARYANTLARI

### 6.1 STORMDUO

```
M02 SWSD STORMDUO 35 A1 WP R9005
```

**Ek Özellikler:**
- Çift taraflı ağır taban
- Güçlendirilmiş mekanizma
- 46mm L lama (opsiyonel)
- Daha yüksek rüzgar dayanımı

### 6.2 CITY SIGN

```
M02 CITY SWSD HA 35 060084 WP R9005T
```

**Ek Özellikler:**
- Hareketli alınlık (HA)
- Şehir tabelası için
- EPDM conta (opitonel)
- Özel proje numaraları

### 6.3 ECO (Ekonomik)

```
M02 APRD 25E 050070
```

**Farklılıklar:**
- 25mm ince gövde
- Daha hafif
- RAL boya yerine ham/alüminyum
- Düşük maliyet

---

## 7. WP (WATERPROOF) ÖZELLİKLERİ

### WP Zorunlu Malzemeleri:

| Malzeme | Açıklama |
|---------|----------|
| BANT EPDM | Kenar contası |
| SU DEPOSU | Su dolgulu taban |
| PET UV | UV korumalı ön yüzey |
| conta | Silikon conta (ek) |

### WP Olmayan (İç Mekan):

| Malzeme | Alternatif |
|---------|------------|
| Su deposu yok | Standart taban |
| EPDM conta | Standart conta |
| PET | Şeffaf PVC |

---

## 8. RENK SEÇENEKLERİ VE MALİYET FARKI

### RAL9005 (Siyah Toz Boya)
- L LAMA: 2.87€/adet
- ÜST KAPAK: 0.78€/m

### RAL9006 (Gri Texture)
- L LAMA: 2.94€/adet
- ÜST KAPAK: 0.76€/m

### HAM (Ham/Alüminyum)
- L LAMA: 2.53€/adet
- ÜST KAPAK: 0.65€/m

**Boya Maliyeti Farkı:**
```
RAL9005 vs HAM = ~0.34€/ayak
Toplam (2 ayak) = ~0.68€ fark
```

---

## 9. MONTAJ SET İÇERİĞİ

**MONTAJ SET SWING KÜÇÜK SU DEPOLU** (~1.11€)

| Parça | Adet | Tip |
|-------|------|-----|
| Civata | 2 | M12 AKB |
| Rondela | 2 | M12 tırtıllı |
| Perçin | 6 | POP 4x20 |
| Köşebent | 8 | 25 LİK VİDALI |
| Vida | 8 | M4x6 YSB |

---

## 10. PAKETLEME

### Kutu İçeriği (1 Adet SWSD A1):
```
1× L LAMA (2 adet, karton tube)
1× ALT PROFİL 6150mm (karton spiral)
1× ÜST KAPAK 6100mm (karton spiral)
1× SU DEPOSU PLASTIK (poşet)
1× MEKANIZMA SETİ (poşet)
1× ARKALIK PP (rulo)
1× PET ÖN (poşet)
1× MONTAJ SETİ (poşet)
```

### Ambalaj Maliyeti:
- Karton: ~0.51€ + 0.47€ = 0.98€
- Poşet: ~0.17€
- **Toplam: ~1.15€**

---

## 11. ÜRETİM AŞAMALARI

```
1. KESİM
   ├─ L Lama kesimi (2× boy)
   ├─ Alt profil kesimi (3.4m)
   └─ Üst kapak kesimi (6.8m)

2. BÜKÜM/ŞEKİLLENDİRME
   ├─ L Lama bükümü
   └─ Rondo köşe (SWRD)

3. MONTAJ
   ├─ L lama + alt profil (cıvata)
   ├─ Mekanizma (yaylar)
   └─ Köşebentler

4. BOYA (varsa)
   ├─ Toz boya
   └─ Kurutma

5. SU DEPOSU MONTAJI
   ├─ Plastik depo
   └─ Su dolumu (28LT)

6. ÖN KORUMA
   └─ PET UV yapıştırma

7. PAKETLEME
   └─ Karton kutu
```

---

## 12. ÖZET KARŞILAŞTIRMA TABLOSU

| Özellik | SWSD 35 A1 WP | SWSD 35 A1 | SWRD 35 A1 WP |
|---------|---------------|------------|---------------|
| Köşe | Gönye (90°) | Gönye | Rondo |
| L Lama | 2× RAL9005 | 2× RAL9005 | 2× RAL9005 |
| Su Deposu | Var | Yok | Var |
| EPDM Conta | Var | Yok | Var |
| Maliyet (Tahmini) | €40-50 | €30-35 | €42-52 |

---

## 13. FIYATLANDIRMA ÇARPANI

| Ürün Tipi | Çarpan | Açıklama |
|-----------|--------|----------|
| Standart | ×1.6 | Katalog fiyatı |
| WP | ×1.7 | +Conta+güvenlik |
| Özel Renk | ×1.65 | +Boya işçilik |
| STORMDUO | ×1.8 | +Ağır taban |

---

## 14. SLAJ ÜRÜN KODU OKUMA

```
M02 SWSD STORMDUO 35 A1 WP R9005 MYZ
                        ↓        ↓   ↓
                   Kalınlık     WP  Renk Özel
                   35mm            RAL
```

### Kod Parçaları:

| Parça | Anlam |
|-------|-------|
| M02 | Ana kategori: A-Pano |
| SWSD | Alt kategori: Swing Double |
| STORMDUO | Model: Storm Duo |
| 35 | Gövde kalınlığı |
| A1 | Ebat: 594×841mm |
| WP | WaterProof |
| R9005 | Renk: Siyah |
| MYZ | Özel: Mıknatıs |

---

## 15. SORUN GİDERME

### Sorun: Yay kırıldı
**Çözüm:** MONTAJ SET SWING küçük → 2 adet YAY CEKME KISA

### Sorun: Su kaçağı
**Çözüm:** BANT EPDM kontrol et, silikon ekle

### Sorun: Grafik yırtıldı
**Çözüm:** PET UV → PET2K (kalın) değişimi

---

*Bu doküman SWSD/SWRD A-Pano ürün ailesini anlamak için referanstır.*
