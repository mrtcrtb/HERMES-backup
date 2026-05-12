# M13 - Slatwall Paneller ve Aksesuar Detaylı Analiz

**Ürün Grubu:** Slatwall (Oluklu Duvar Paneli) Sistemleri ve Aksesuar
**BOM Kayıtlı Ürün:** 124 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M13 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| SC | Slatwall Channel (Oluklu kanal) | 29 |
| SCD | Slatwall Channel Dual | 22 |
| SCS | Slatwall Channel Stand | 19 |
| SCSW | Slatwall Channel Stand Wall | 15 |
| SCR | Slatwall Channel Rack | 10 |
| PRJ | Project (Özel) | 7 |
| SCRD | Slatwall Channel Rack Dual | 7 |
| SWD | Slatwall Wall Dual | 5 |

### Ürün Kodlama Sistemi

```
M13 [TIP] [BOYUT]-[KANAL] [DESEN]
 │     │      │          │
 │     │      │          └─── Desen (BY=beyaz, KY=kayin, ARM=armut)
 │     │      └─── Boyut-Kanal sayisi (08221800-7=822x1800mm, 7 kanalli)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### DSS - Slatwall Stand
```
M13 DSS 08221800-7 ARM
Slatwall 822x1800mm 7 Kanalli Armut Desen
Maliyet: 87.94€

M13 DSS 08221800-7 BY 1967
Slatwall 822x1800mm 7 Kanalli Beyaz Panel/Taban
Maliyet: 85.57€

M13 DSS 08221800-7 KY
Slatwall 822x1800mm 7 Kanalli Kayin Desen
Maliyet: 87.94€
```

### SCS - Slatwall Channel Stand
```
M13 SCS
Slatwall ayakli stand sistemleri
```

---

## SLATWALL SISTEMI

### Slatwall Nedir?

Slatwall (oluklu duvar paneli), perakende mağazalarında yaygın olarak kullanılan bir duvar kaplama sistemidir. Yatay oluklar sayesinde çeşitli aksesuarlar (raflar, kancalar, askılar) takılabilir.

### Kanal Sayıları
- **7 Kanallı:** Standart (822x1800mm)
- **5 Kanallı:** Kısa boy
- **12 Kanallı:** Uzun boy

### Desen Seçenekleri
- **BY:** Beyaz
- **KY:** Kayın
- **ARM:** Armut
- **定制:** Özel desenler

---

## URUN DETAYLARI

### DSS - Duvar Monte Slatwall
```
M13 DSS [EN]x[YUKSEKLIK]-[KANAL_SAYISI] [DESEN]
             │                │              │
             │                │              └─── Yuzey desen
             │                └─── Oluk/kanal sayisi
             └─── Panel ebatlari (mm)
```

**Örnek Boyutlar:**
- 822x1800mm (standart perakende)
- 1000x2000mm (buyuk magaza)
- 600x1200mm (kucuk alan)

### SCS - Slatwall Stand (Ayakli)
```
M13 SCS
Duvar paneline ayak eklenmis hali
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDF:** Panel govdesi
- **MDFLAM:** Lake kaplı MDF yuzeyler
- **AHŞAP:** Masif ahşap desenler

### Yuzey Islemleri
- **BASKISIZ:** Ham MDF
- **BASKILI:** UV dijital baskı
- **LAMINE:** Melamin kaplı

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Slatwall Panels** - Oluklu duvar panelleri
- **Pegboard Systems** - Delikli panel sistemleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M13) |
|---------|-------|------------|
| Kanal sayisi | 6-8 | 5-12 |
| Malzeme | MDF, MFC | MDFLAM |
| Desen | Beyaz, wenge | Beyaz, kayin, armut |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M13 DSS 08221800-7 ARM | Slatwall Armut 7 Kanalli | 87.94€ |
| M13 DSS 08221800-7 BY 1967 | Slatwall Beyaz 7 Kanalli | 85.57€ |
| M13 DSS 08221800-7 KY | Slatwall Kayin 7 Kanalli | 87.94€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **140-175€**

---

## M13 SLATWALL AKSESUARLARI

Slatwall panelleri ile kullanılan aksesuarlar:
- **Askılar:** Raf askıları
- **Raflar:** Cam raf, ahşap raf
- **Kancalar:** Tekli/çoklu kancalar
- **Sepetler:** Tel sepetler

---

## M13 URUN AILESI OZETI

```
M13 SLATWALL PANEL VE AKSESUAR (124 urun)
├── DSS - Duvar Monte Slatwall
│   ├── 7 kanalli (standart)
│   ├── 12 kanalli (uzun)
│   └── Desen: BY, KY, ARM
├── SCS - Slatwall Stand (ayakli)
├── SCD - Slatwall Dual (cift tarafli)
├── SCR - Slatwall Rack (raf sistemli)
└── PRJ - Özel Projeler
    └── MagazaICI tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
