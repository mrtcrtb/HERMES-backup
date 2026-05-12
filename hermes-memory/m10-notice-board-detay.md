# M10 - Notice Board (İlan Panosu) Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** İlan Panoları (Notice Boards, Menü Boardları)
**BOM Kayıtlı Ürün:** 607 ürün (Sheet3)
**Alt Tipler:** SC (Standard/Counter), PS (Pedestal Stand), DS (Dynamic Stand)
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M10 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| SC | Standart Counter (Tezgah tipi) | 603 ürün |
| PS | Pedestal Stand (Ayaklı Stand) | 3 ürün |
| DS | Dynamic Stand (Dinamik Ayaklı) | 1 ürün |

### Ürün Boyut Kategorileri

| Kategori | Açıklama | Örnek Ebatlar |
|----------|----------|---------------|
| MIDI | Orta boy | 790x700mm, 920x600mm |
| MAXI | Büyük boy | 50mm derinlik, 56mm genişlik |
| SUPER MAXI | Extra large | 125mm derinlik |

### Zemin Tipleri

| Kod | Açıklama |
|-----|----------|
| MDCB | Mantar Zemin (Cork Board) |
| MJSB | Mantar + Jumbo Stand Base |
| NBS | Sac Zemin (Normal Base) |

### Kapak Tipleri

| Kod | Açıklama |
|-----|----------|
| TC | Temperli Cam (Tempered Glass) |
| UTI | UV Tutkalı (UV Tulğalı) |
| LED | LED Aydınlatmalı |

### Ön Yüz Seçenekleri

| Kod | Açıklama |
|-----|----------|
| H2 V2 | 4 adet A4 boyut |
| H3 V2 | 6 adet A4 boyut |
| H3 V3 | 9 adet A4 boyut |
| H4 V2 | 8 adet A4 boyut |
| H4 V3 | 12 adet A4 boyut |
| H5 V2 | 10 adet A4 boyut |
| H5 V3 | 15 adet A4 boyut |

---

## BOM MALİYET ANALİZİ

### Örnek Ürün: M10 SC MDCB H2 V3 TC LED UTI

**Ürün Adı:** MİDİ NOTİCE BOARD MANTAR ZEMİN H2 V3 6A4 T.CAM /LEDLİ /UTILI
**BOM Maliyet:** ~54.61€ (LED'li + UV tutkallı versiyon)

| Malzeme Kodu | Malzeme Adı | Miktar | Birim | Toplam |
|--------------|-------------|--------|-------|---------|
| H01 73 MD1 6100 | İLAN DOLAP MİDİ ALT PROFİL | 3.6m | 4.55€/m | 16.36€ |
| H01 73 MD2 6100 | İLAN DOLAP MİDİ ÜST PROFİL | 3.6m | 1.77€/m | 6.39€ |
| H08 01 004 0Y2D | CAM BNB 4mm ZIMPARA+TEMPER | 1 | 5.56€ | 5.56€ |
| H05 89 002 1250 | MANTAR ZEMİN 2MM | 0.625 | 3.83€/m | 2.39€ |
| H18 30 001 2A24 | ADAPTÖR İLAN DOLAP 2A IP67 | 1 | 6.39€ | 6.39€ |
| H18 20 001 5MT0 | LED ŞERİT 5MTx8mm IP65 | 1 | 2.23€ | 2.23€ |
| H05 40 001 4210 | AMORTİSÖR 42CM 100N | 1 | 2.11€ | 2.11€ |
| H05 36 001 | KİLİT İLAN DOLAP MİDİ | 1 | 1.74€ | 1.74€ |
| H03 01 001 0.5 | GALVANİZ SAC 0.5mm | 0.25 | 8.75€ | 2.19€ |
| H50 92 U60 | SÜNGER MAVİ U60 PROFIL | 3.6m | 0.31€/m | 1.12€ |
| H07 50 001/002 | FİTİL İLAN DOLAP (İÇ+DIŞ) | 7m | 0.18€/m | 1.08€ |
| Diğer | Montaj vidaları, köşebentler | - | - | ~7.05€ |

### Maliyet Dağılımı

```
PROFILLER (ÜST+ALT)    ████████████████████████░░░░  42%
ELEKTRİK (LED+ADAPTÖR) ████████████░░░░░░░░░░░░░░░░  16%
CAM + MANTAR           ████████████░░░░░░░░░░░░░░░░  14%
DİĞER (kilit, amorti) ████████████░░░░░░░░░░░░░░░░░  28%
```

---

## NOTICE BOARD TIPLERİ VE ÖZELLİKLERİ

### SC - Standart Counter Tipleri

```
M10 SC [BOYUT] [ZEMİN] [YÜKSEKLİK] [GENİŞLİK] [KAPAK] [OPSIYONEL]
     │         │         │            │         │         │
     │         │         │            │         │         └── LED, UTI, TKR (tekerlekli)
     │         │         │            │         └── TC (temperli cam)
     │         │         │            └── V2, V3 (sütun x satır)
     │         │         └── H2, H3, H4, H5 (yükseklik tipi)
     │         └── MDCB (mantar), MJSB, NBS (zemin tipi)
     └── MD (midi), MAXI, SUPER MAXI
```

### PS - Pedestal Stand

```
M10 PS [TIP] [ZEMİN] [YÜKSEKLİK] [GENİŞLİK] [KAPAK]
     │       │       │            │         │
     │       │       │            │         └── TC (temperli cam)
     │       │       │            └── V2, V3
     │       │       └── H2, H3, H4, H5
     │       └── NBS (sac zemin), MANTAR
     └── NBCB (eliptik ayak)
```

### DS - Dynamic Stand

```
M10 DS [TIP] [ZEMİN] [YÜKSEKLİK] [GENİŞLİK] [KAPAK]
     │       │       │            │         │
     │       │       │            │         └── TC
     │       │       │            └── V2
     │       │       └── H2
     │       └── NBS
     └── Dynamic ayaklı sistem
```

---

## SAMET KARŞILAŞTIRMASI

SAMET 53 notice board/infoboard ürününe karşılık ORES M10'un 607 ürünü var.

### SAMET Notice Board Kategorileri

| SAMET Kategori | Ürün Sayısı | Açıklama |
|----------------|-------------|----------|
| Notice Boards | 21 | İç mekan panoları |
| Outdoor Notice Boards | 8 | Dış mekan panoları |
| Infoboards | 6 | Bilgi panoları |
| Outdoor Infoboards | 9 | Dış mekan infoboard |
| Infoboards + Light | 6 | Işıklı infoboard |

### SAMET Ürün Tipleri

| SAMET Ürün | ORES Karşılığı | Açıklama |
|------------|----------------|----------|
| Slim Notice Board Magnetic | SC | 35mm derinlik, manyetik |
| Slim Notice Board Cork | SC | 35mm derinlik, mantar |
| Magnetic Notice Board Dynamic | SC | Dinamik manyetik |
| Basic Notice Board Magnetic | SC | Standart dış mekan |
| MAXI Notice Board Magnetic | MAXI SC | 67mm derinlik |
| MIDI Notice Board Magnetic | MIDI SC | 50mm derinlik |
| Super Maxi Notice Board | SUPER MAXI SC | 125mm derinlik |
| Classic Menuboard | PS/NBS | Eliptik ayak |
| Lockable Menuboard | SC + Kilit | Kilitli versiyon |
| LED Infoboard | SC + LED | LED'li versiyon |
| Sliding Door Notice Board | SC | Sürgülü kapak |
| Roller Sliding Door | SC + RULO | Silindirik sürgü |

---

## TEKNİK ÖZELLİKLER

### Profil Sistemleri
- **Üst Profil:** İLAN DOLAP MİDİ 50'lik (H01 73 MD2)
- **Alt Profil:** İLAN DOLAP MİDİ 50'lik (H01 73 MD1)
- **Menteşe Profili:** NBS menteşe profili (H01 70 NB3)

### Elektrik Sistemleri
- **LED Şerit:** 5mt x 8mm, 2835, DC12V, IP65, 12W/m
- **Adaptör:** 2 Amper IP67 (MSWP-24-12)
- **Kablo:** 2x0.50mm² NV-Y

### Mekanik Bileşenler
- **Kilit:** Dil şeklinde özel kilit (H05 36 001)
- **Amortisör:** 42cm 100N (H05 40 001 4210)
- **Mantar Zemin:** 2mm, 125cm x 32mt/rulo
- **Cam:** Temperli 4mm zımpara+temper

### Aksesuarlar
- Raptiye (renkli mantar zemin için)
- Sünger U60 profil (sürmeli NSR)
- Fitil (iç + dış cam için)

---

## FİYATLANDIRMA ÇARPANLARI

BOM maliyetinden satış fiyatına:
- **Katalog Fiyatı:** BOM × 1.5991
- **OresQuote Satış:** BOM × 1.9734

Örnek: Notice Board MIDI LED (BOM ~54.61€)
- Katalog: ~87.32€
- OQ Satış: ~107.74€

---

## M10 ÜRÜN AİLESİ ÖZETİ

```
M10 NOTICE BOARD (607 urun)
├── SC - Standart Counter (603 urun)
│   ├── MIDI (790x700, 920x600mm)
│   ├── MAXI (50mm derinlik)
│   └── SUPER MAXI (125mm derinlik)
│   ├── Zemin: MDCB (mantar), MJSB, NBS (sac)
│   ├── Yukseklik: H2, H3, H4, H5
│   ├── Genislik: V2, V3
│   └── Kapak: TC (cam), LED, UTI (UV tutkal), TKR (tekerlek)
├── PS - Pedestal Stand (3 urun)
│   └── Eliptik ayaklı sistem
└── DS - Dynamic Stand (1 urun)
    └── Dinamik ayaklı sistem

Kapasite (A4 adedi): 4A4, 6A4, 8A4, 9A4, 10A4, 12A4, 15A4
```

---

## SAMET vs ORES DEĞERLENDİRME

### Güçlü Yönler (ORES)
- Daha geniş ürün yelpazesi (607 vs 53 ürün)
- Farklı boyut seçenekleri (MIDI, MAXI, SUPER MAXI)
- LED ve UV tutkal opsiyonları
- Daha uygun fiyatlandırma (BOM bazlı)

### Güçlü Yönler (SAMET)
- Deco Base, Steel Base gibi estetik ayak seçenekleri
- E6/EV1 standart eloksal kalitesi
- IP56 norm uyumlu dış mekan seçenekleri
- Kurvamsı (Curved) tasarımlar

### Fırsatlar
- SAMET Sliding Door → ORES sürmeli kapak versiyonu
- SAMET Roller → ORES silindirik sürgü sistemi
- Premium segment için Deco/Steel Base tasarımları

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel, SAMET prdocuts-en.csv, Ürün Açıklamalar.xlsx
