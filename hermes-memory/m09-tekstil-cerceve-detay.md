# M09 - Tekstil Çerçeve (FF Profil) Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Tekstil Çerçeveler (Fabric/Textile Frame Systems)
**BOM Kayıtlı Ürün:** 1,511 ürün (Sheet3), 1,485 BOM satırı (Sheet1)
**FF Profil Derinlikleri:** FF17, FF32, FF34, FF37, FF45, FF49, FF50, FF55, FF80, FF90, FF95, FF110, FF150, FF160, FF200
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M09 ÜRÜN YAPISI

### FF Profil Tipleri

| Profil | Derinlik | Kullanım Alanı | LED Opsiyonu |
|--------|----------|-----------------|-------------|
| FF17 | 17mm | Küçük çerçeveler | Hayır |
| FF32 | 32mm | Orta boy çerçeveler | Evet (FF32+LED) |
| FF34S/B | 34mm | Standart/Geniş | Evet (FF34+LED) |
| FF37 | 37mm | Orta-büyük | Hayır |
| FF45 | 45mm | Popüler standart | Hayır |
| FF49 | 49mm | Orta-büyük | Hayır |
| FF50 | 50mm | Standart | Hayır |
| FF55 | 55mm | Büyük boyutlu | Evet (FF55+LED) |
| FF80 | 80mm | Büyük format | Hayır |
| FF90 | 90mm | Büyük format | Evet (FF90N+LED) |
| FF95 | 95mm | Büyük format | Evet (FF95+LED) |
| FF110 | 110mm | Very large | Evet (FF110+LED) |
| FF150 | 150mm | Extra large | Hayır |
| FF160 | 160mm | Extra large | Evet (FF160+LED) |
| FF200 | 200mm | Mega format | Hayır |

### FF Profil Kodlama Sistemi

```
M09 FF 110 050070 LED
│  │ │  │   │      │
│  │ │  │   │      └─── LED (ışıklı) / WM (duvar montaj) / SB (sac ayak)
│  │ │  │   └─── Boyut (mm): 500x700
│  │ │  └─── FF Profil derinliği (mm)
│  │ └─── Ürün tipi (FF = Tekstil Frame)
│  └─── Ana ürün grubu (M09)
```

---

## BOM MALİYET ANALİZİ

### Örnek Ürün: M09 FF 110 050070 LED

**Ürün Adı:** TEKSTİL ÇERÇEVE FF110 T.T B2/YANDAN LEDLİ/DUVARA MONTE
**BOM Maliyet:** 52.25€

| Malzeme Kodu | Malzeme Adı | Miktar | Birim Fiyat | Toplam |
|--------------|-------------|--------|-------------|---------|
| H01 25 110 6100 MEV1 | TEKSTİL ÇERÇEVE PROFİLİ FF110 (LED IŞIKL | 2.5m | 8.35€/m | 20.87€ |
| H18 20 24V 15W | LED MODÜL 495x27.5x15.6mm IP64 DC24V | 2 | 8.01€ | 16.02€ |
| H18 30 004 3A4012 | ADAPTÖR MASA-PRİZ TİPİ 3AMPER 12VDC | 1 | 7.61€ | 7.61€ |
| H06 01 61 GLV V | KÖŞEBENT TEKSTİL ÇERÇEVESİ BÜYÜK | 4 | 0.27€ | 1.09€ |
| H06 02 003 | ALM.L KÖŞEBENT 5mm | 8 | 0.31€ | 2.48€ |
| H06 30 005 GLV | KANALİÇİ APARAT DİNAMİK ÇERÇEVE | 12 | 0.38€ | 0.45€ |
| H18 42 025 3x075 GR | FİŞLİ KABLO 2.5MT 3x0.75 | 1 | 1.62€ | 1.62€ |
| H39 004 | MONTAJ SET 4 LÜ DÜBEL+VİDA | 1 | 0.07€ | 0.07€ |
| H50 64 001 | BALONLU NAYLON 1.KALİTE (50mt/rulo) | 1 | 0.12€ | 0.12€ |
| H50 00 ZFOLD... | KARTON LEVHA Z FOLD 1500x1000mm | 0.5 | 0.58€ | 0.29€ |

### Maliyet Dağılımı

```
LED MODÜL + ADAPTÖR    ████████████████████░░░░░░░░  45%
FF110 PROFİL           ███████████░░░░░░░░░░░░░░░░░  40%
DİĞER (montaj, amb.)   ███░░░░░░░░░░░░░░░░░░░░░░░░░  15%
```

---

## MONTASYON TİPLERİ

| Kod | Açıklama | Örnek |
|-----|----------|-------|
| T.T | Tavana/Tavanda | Duvar üstü montaj |
| WM | Wall Mount (Duvar Montaj) | Duvara monte |
| SB | Sac Ayak (Stand Base) | Ayaklı stand |
| ZM | Zemin Montaj | Yerden montaj |
| LED | Işıklı versiyon | Edge-lit LED |
| ZLED | Zemin LED | Zemine LED'li |

---

## SAMET KARŞILAŞTIRMASI

SAMET 29 tekstil ürününe karşılık ORES M09'un 1,511 ürünü var.

### SAMET Tekstil Frame Ürünleri

| SAMET Ürün | ORES Karşılığı | Açıklama |
|------------|----------------|----------|
| Textile Frame FF17 | FF17 | 17mm derinlik, küçük format |
| Textile Frame FF32+LED | FF32+LED | 32mm LED'li |
| Textile Frame FF34S/B | FF34 | 34mm single/bilateral |
| Textile Frame FF37 | FF37 | 37mm derinlik |
| Textile Frame FF45 | FF45 | 45mm popüler standart |
| Textile Frame FF49 | FF49 | 49mm derinlik |
| Textile Frame FF50 | FF50 | 50mm derinlik |
| Textile Frame FF55+LED | FF55+LED | 55mm LED'li |
| Textile Frame FF80 | FF80 | 80mm derinlik |
| Textile Frame FF90 | FF90 | 90mm derinlik |
| Textile Frame FF90N+LED | FF90N+LED | 90mm narrow LED |
| Textile Frame FF95+LED | FF95+LED | 95mm LED'li |
| Textile Frame FF110+LED | FF110+LED | 110mm LED'li |
| Textile Frame FF150 | FF150 | 150mm derinlik |
| Textile Frame FF160+LED | FF160+LED | 160mm LED'li |
| Textile Frame FF200 | FF200 | 200mm mega format |
| LED Illuminated Textile Counter | FF + Counter | Işıklı tezgah |
| Pop-up Textile | Pop-up FF | Katlanabilir tekstil |
| Outdoor Textile Frame | FF (outdoor) | Dış mekan tekstil |

---

## TEKNIK ÖZELLİKLER

### FF Profil Standartları
- **Malzeme:** E6/EV1 eloksal alüminyum
- **Renk:** Standart gümüş, opsiyonel RAL
- **Montaj:** Snap (çıtçıt) sistem

### LED Sistemleri
- **Tip:** Edge-lit (kenar aydınlatma)
- **Voltaj:** 24V DC
- **LED Modül:** 495x27.5x15.6mm IP64
- **Adaptör:** 24V 3A-5A masa/priz tipi

### Ambalaj
- Balonlu naylon (50mt/rulo)
- Z-fold karton (1500x1000mm)
- Ürüne göre özel paketleme

---

## FİYATLANDIRMA ÇARPANLARI

BOM maliyetinden satış fiyatına:
- **Katalog Fiyatı:** BOM × 1.5991
- **OresQuote Satış:** BOM × 1.9734

Örnek: FF110 LED (BOM 52.25€)
- Katalog: ~83.55€
- OQ Satış: ~103.09€

---

## M09 ÜRÜN AİLESİ ÖZETİ

```
M09 TEKSTİL ÇERÇEVE (1,511 ürün)
├── FF17  (17mm) - Küçük format
├── FF32  (32mm) - Orta boy / LED opsiyonu
├── FF34S (34mm) - Standart
├── FF34B (34mm) - Geniş
├── FF37  (37mm) - Orta-büyük
├── FF45  (45mm) - Popüler standart
├── FF49  (49mm) - Orta-büyük
├── FF50  (50mm) - Standart
├── FF55  (55mm) - Büyük / LED opsiyonu
├── FF80  (80mm) - Büyük format
├── FF90  (90mm) - Büyük format
├── FF95  (95mm) - Büyük / LED opsiyonu
├── FF110 (110mm) - Very large / LED
├── FF150 (150mm) - Extra large
├── FF160 (160mm) - Extra large / LED
└── FF200 (200mm) - Mega format

Montaj Tipleri: T.T (tavan) | WM (duvar) | SB (sac ayak) | ZM (zemin)
LED: Edge-lit 24V sistem
```

---

## SAMET vs ORES DEĞERLENDİRME

### Güçlü Yönler (ORES)
- Çok daha geniş ürün yelpazesi (1,511 vs 29 ürün)
- FF17-FF200 arası tüm derinlik seçenekleri
- Farklı montaj tipleri (T.T, WM, SB, ZM)
- BOM bazlı uygun fiyatlandırma
- LED ve non-LED seçenekleri

### Güçlü Yönler (SAMET)
- E6/EV1 standart eloksal kalitesi
- Daha şık tasarım detayları
- Uluslararası marka bilinirliği

### Fırsatlar
- SAMET Outdoor Textile → ORES outdoor FF serisi
- SAMET LED Textile Counter → ORES LED'li tezgah
- Premium segment için tasarım iyileştirmesi

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel, SAMET prdocuts-en.csv, Ürün Açıklamalar.xlsx
