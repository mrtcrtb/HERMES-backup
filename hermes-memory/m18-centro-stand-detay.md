# M18 - Centro Stand ve Slatwall Detaylı Analiz

**Ürün Grubu:** Centro Stand, Slatwall ve Mağaza İçi Teşhir Sistemleri
**BOM Kayıtlı Ürün:** 327 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M18 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| CFP | Centro Form Pano | 134 |
| C | Centro (Stand) | 38 |
| CP | Centro Panel | 33 |
| CCB | Centro Cantalı Board | 17 |
| CD | Centro Display | 9 |
| CB4 | Cantalı Board 4 | 8 |
| CG3 | Centro Gir 3 | 7 |
| CB3 | Cantalı Board 3 | 6 |

### Ürün Kodlama Sistemi

```
M18 [TIP] [OZELLIK] [BOYUT] [KANAL/DESEN]
 │     │      │         │           │
 │     │      │         │           └─── Kanal sayisi veya desen
 │     │      │         └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### C - Centro Stand
```
M18 C CANTA PLS
Centro Stand Cantasi Plastik Vakum Siyah Tekerlekli
Maliyet: 64.16€

M18 C DSS 075100-5 KARKAS
U Karkas Centro Slatwall Cift Tarafli Dis:750x980mm
Maliyet: 50.18€

M18 C DSS 075200-12 BY
Centro Slatwall 750x2000mm 12 Kanalli/Beyaz Desen
Maliyet: 90.86€
```

### CFP - Centro Form Pano
```
M18 CFP
Centro formlu pano sistemleri
```

---

## CENTRO SISTEMI

### Centro Nedir?

Centro, perakende mağazaları için geliştirilmiş modüler teşhir sistemidir. Slatwall paneller, cantalı boardlar ve çeşitli aksesuarlardan oluşur.

### Ana Özellikler
- **Modüler:** Parçalar birleştirilebilir
- **Kanalli:** Slatwall tipi oluklu yuzey
- **Cantalı:** Çanta asılabilen boardlar

---

## URUN DETAYLARI

### DSS - Centro Slatwall
```
M18 C DSS [EN]x[YUKSEKLIK]-[KANAL] [DESEN]
              │              │         │
              │              │         └─── BY=beyaz, KY=kayin vb.
              │              └─── Kanal sayisi
              └─── Ebat (mm)
```

**Kanal Sayıları:**
- **5 Kanallı:** Kısa boy (750x1000mm)
- **12 Kanallı:** Standart boy (750x2000mm)

### Cantalı Board Serisi
```
M18 CCB
Centro Cantali Board (17 urun)

M18 CB4
Cantalı Board 4lu (8 urun)

M18 CB3
Cantalı Board 3lü (6 urun)
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDF:** Govde ve taban
- **MDFLAM:** Lake kaplı MDF yuzeyler
- **AHŞAP:** Masif ahşap bileşenler

### Yuzey Islemleri
- **BASKISIZ:** Ham MDF
- **BASKILI:** UV dijital baskı
- **LAMINE:** Melamin kaplı

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Centro Systems** - Centro modüler sistemleri
- **Slatwall Displays** - Slatwall teşhir sistemleri
- **Store Fixtures** - Mağaza donanımları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M18) |
|---------|-------|------------|
| Kanal sayisi | 6-10 | 5-12 |
| Malzeme | MDF, MFC | MDFLAM |
| Canta asilabilir | Evet | Evet |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M18 C CANTA PLS | Centro Stand Cantasi Tekerlekli | 64.16€ |
| M18 C DSS 075100-5 KARKAS | Centro Slatwall 5 Kanalli | 50.18€ |
| M18 C DSS 075200-12 BY | Centro Slatwall 12 Kanalli | 90.86€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **80-180€**

---

## M18 URUN AILESI OZETI

```
M18 CENTRO STAND VE SLATWALL (327 urun)
├── C - Centro Stand (38)
│   ├── DSS: Slatwall paneller
│   └── CANTA: Cantali sistemler
├── CFP - Centro Form Pano (134)
│   └── Formlu pano komponentleri
├── CP - Centro Panel (33)
│   └── Paneller
├── CCB/CB4/CB3 - Cantali Boardlar
│   └── Canta asilabilen boardlar
└── CD - Centro Display (9)
    └── Display standlari
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
