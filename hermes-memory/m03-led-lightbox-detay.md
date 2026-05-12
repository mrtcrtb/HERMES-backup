# M03 - LED Lightbox Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Işıklı Ürünler (LED Lightbox, Kristal, Totem, ALM)
**BOM Kayıtlı Ürün:** 750 ürün (Sheet3)
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M03 ÜRÜN TİPLERİ

| Tip | Açıklama | Örnek Ürün |
|-----|----------|------------|
| CLD | Kristal LED - Askılı/sopalı sistem | CLD A4D X3, CLD A1D X1 |
| ESLD | Totem LED - Zemine dik tip | ESLD 030120, ESLD 034124 |
| AL S | ALM Tava Zemin LED | AL S 22 331x520D |
| LED | Standart LED Lightbox | LED 042060, LED 050070 |

---

## BOM MALİYET ANALİZİ

### CLD Kristal LED Serisi
| Ürün Kodu | BOM Maliyet | Açıklama |
|-----------|-------------|----------|
| CLD A4D X3 0LED | **39.74€** | Kristal LEDsiz (en ucuz) |
| CLD A1D X1 | **72.16€** | Kristal A1 Dikey LED |
| CLD A2D X1 | **45.25€** | Kristal A2 Dikey LED |

### ESLD Totem LED Serisi
| Ürün Kodu | BOM Maliyet | Açıklama |
|-----------|-------------|----------|
| ESLD 030120 | **56.27€** | Totem Işıksız |
| ESLD 034124 | **75.43€** | Totem LED (342x1240mm) |

### AL S ALM Tava Zemin LED
| Ürün Kodu | BOM Maliyet | Açıklama |
|-----------|-------------|----------|
| AL S 22 331x520D | **46.67€** | ALM Tava LED küçük |
| AL S 22 1764x350D | **120.27€** | ALM Tava LED büyük |

---

## ESLD TOTEM LED - DETAYLI BOM (ESLD 034124)

| Malzeme | Birim | Maliyet |
|---------|-------|---------|
| LED MODÜL 24V | 1 adet | 5.76€ |
| ADAPTÖR 24V 5A | 1 adet | 7.61€ |
| TABAN SAC 6mm | 1 adet | 7.08€ |
| TAVAN SAC 2mm | 1 adet | 4.86€ |
| PROFIL TOTEM 46mm | ~2m | 22.50€ |
| POLIKARBON LEVHA | 1 adet | 15.03€ |
| GİYOTİN KESİM | - | 0.50€ |
| TOZ BOYAMA | - | 3.00€ |
| MONTAJ | - | 4.50€ |
| **TOPLAM** | | **~75.43€** |

---

## SAMET KARŞILAŞTIRMASI

SAMET 619 ürünlük katalogunda karşılık gelen ürünler:

### SAMET Light Boxes & Illuminated (25 ürün)

| SAMET Ürün | ORES Karşılığı | Açıklama |
|------------|----------------|----------|
| Classic Light Box "Round Corners" | CLD | 32mm profil, yuvarlatılmış köşe |
| Classic Light Box "Mitred Corners" | CLD | 32mm profil, kesme köşe |
| Slim Light Box | LED | 40mm genişlik, 65mm derinlik |
| Delta Light Box LED | LED | Delta tasarım |
| Led Frame - 25/30/35/46 mm | CLD/LED | Tek/çift taraflı LED çerçeveler |
| Backlit Slim Light Box LED | LED | Arkadan aydınlatmalı slim |
| Menu Case "LED Illuminated" | CLD | Menü kutusu LED |
| Light Box Stand | CLD + Stand | Ayaklı lightbox |
| Totem "Semi" | ESLD | Yarım totem |
| Totem "Ganz" | ESLD | Tam totem |
| Crystal LED Frame - Wall Mounted | CLD | Kristal duvar tipi |
| Crystal LED - Cable Displays | CLD | Kristal askı sistemi |
| Magnet LED Frame | LED | Mıknatıslı LED çerçeve |
| Chrome Lightbox Stand | LED | Krom görünümlü |
| LED Flat Panel | LED | Düz LED panel |
| LED Illuminated Textile Counter | CLD + Counter | Işıklı tezgah |

### Teknik Karşılaştırma

| Özellik | SAMET | ORES (M03) |
|---------|-------|-------------|
| Profil genişliği | 18-46mm | 20-60mm |
| LED tipi | Edge-lit, Backlit | Edge-lit, Backlit |
| Montaj | Duvar, askı, ayak, totem | Duvar, askı, ayak, totem |
| Malzeme | E6/EV1 eloksal Alüminyum | Alüminyum + sac |
| Kullanım alanı | İç mekan | İç/dış mekan (daha geniş) |

---

## FİYATLANDIRMA ÇARPANLARI

BOM maliyetinden satış fiyatına:
- **Katalog Fiyatı:** BOM × 1.5991
- **OresQuote Satış:** BOM × 1.9734

Örnek: Totem LED BOM 75.43€
- Katalog: ~120.61€
- OQ Satış: ~148.79€

---

## ÖNEMLİ TЕХНИК ÖZELLİKLER

### LED MODÜL SEÇİMİ
- 24V LED modül standart
- Adaptör: 24V 5A (7.61€)
- LED modül: 5.76€ (birimi)

### PROFIL TİPİ
- Totem: 46mm geniş profil
- Kristal: 25-35mm standart profil
- Slim: 40mm extra derin profil

### SAC MALZEME
- Taban: 6mm sac (ağırlık için)
- Tavan: 2mm sac (yapısal)
- Toz boyama: Standart

---

## M03 ÜRÜN AİLESİ ÖZETİ

```
M03 LED LIGHTBOX (750 ürün)
├── CLD - Kristal LED (28 ürün)
│   ├── Askılı sistem (duvar/tablo)
│   ├── LED opsiyonlu
│   └── Sac gövde + alüminyum çerçeve
├── ESLD - Totem LED (22 ürün)
│   ├── Zemine dik tip
│   ├── LED modül + adaptör
│   └── Sac taban + profil gövde
├── AL S - ALM Tava LED (4 ürün)
│   ├── Aynalı tasarım
│   └── Zemin tipi
└── LED - Standart LED (30 ürün)
    ├── Edge-lit (kenar aydınlatma)
    ├── Backlit (arka aydınlatma)
    └── Slim/deep profilli
```

---

## SAMET vs ORES DEĞERLENDİRME

### Güçlü Yönler (ORES)
- Daha geniş ürün yelpazesi (750 vs 25 ürün)
- Farklı boyut seçenekleri
- Daha uygun fiyatlandırma (BOM bazlı)
- Türkiye üretimi

### Güçlü Yönler (SAMET)
- Daha şık tasarımlar (Crystal, Chrome)
- Premium segment
- Uluslararası marka bilinirliği
- E6/EV1 standart eloksal

### Fırsatlar
- SAMET Crystal LED → ORES CLD Crystal serisi
- SAMET Chrome → ORES Krom görünümlü seçenek
- Premium segment için tasarım iyileştirmesi

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel, SAMET prdocuts-en.csv, Ürün Açıklamalar.xlsx
