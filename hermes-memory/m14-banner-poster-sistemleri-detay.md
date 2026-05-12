# M14 - Banner ve Poster Sistemleri Detaylı Analiz

**Ürün Grubu:** Banner, Poster, Roll-Up ve Teşhir Baskı Sistemleri
**BOM Kayıtlı Ürün:** 73 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M14 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PANO | Pano (genel) | 18 |
| BB | Banner Binder / Board Binder | 13 |
| EB | Exhibiton Banner | 13 |
| PRJ | Project (Özel) | 13 |
| FRD | Frame Display | 7 |
| BP | Banner Poster | 3 |
| BRF | Banner Roll Frame | 3 |
| BAN | Banner | 1 |

### Ürün Kodlama Sistemi

```
M14 [TIP] [OZELLIK] [BOYUT] [YUZEY]
 │     │      │         │       │
 │     │      │         │       └─── Yuzey islemi (BSK=baskili, SB=baski)
 │     │      │         └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### BAN - Banner
```
M14 BAN BAG 90
Canta Eco Banner 90 Lik
Maliyet: 0.44€

M14 BAN BAG 120
Canta Eco Banner 120 Lik
```

### BB - Board Binder (TRAP)
```
M14 BB 065196 02294
Board Binder (TRAP) 650x1960mm MDFLAM18mm/Baskisiz
Maliyet: 47.93€

M14 BB 065196 02294 BSK
Board Binder (TRAP) 650x1960mm MDFLAM18mm/Baskili
Maliyet: 107.81€
```
**Fiyat Farkı:** Baskılı versiyon ~60€ daha pahalı (maliyet artışı)

### EB - Exhibition Banner
```
M14 EB
Fuar banner sistemleri
```

---

## URUN DETAYLARI

### BB - Board Binder (TRAP) Serisi
```
M14 BB [EN]x[YUKSEKLIK] [PRJ_KODU] [YUZEY]
          │           │              │
          │           │              └─── BSK=baskili, SB=baskisiz
          │           └─── Proje kodu
          └─── Ebat (mm)
```

**Kullanim Alanlari:**
- Perakende mağazalar (fiyat gosterimi)
- Fuaye ve lobby alanları
- Fuar ve etkinlikler

### BAN - Banner Cantalari
```
M14 BAN BAG [EBAT]
             │
             └─── Ebat (90, 120, 150, 200 vb.)
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDFLAM:** Lake kaplı MDF (18mm standart)
- **MDF:** Orta yoğunluklu sunta
- **ALU:** Alüminyum çerçeve
- **PVC:** PVC banth

### Yuzey Islemleri
- **BASKISIZ:** Ham yuzey
- **BASKILI:** UV dijital baskı (tek/çift taraflı)
- **LAMINE:** Parlak/mat lamine

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Roll-Up Banner** - Rulo banner standları
- **X-Banner** - X stand banner
- **Pop-Up Banner** - Popup fuar bannerları
- **Board/Binder** - Pano bindıer sistemleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M14) |
|---------|-------|------------|
| Banner cantasi | Yok | Var (eco) |
| Board binder | Yok | Var (TRAP serisi) |
| Baski secenegi | Tek/çift | Tek/çift |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M14 BAN BAG 90 | Canta Eco Banner 90 | 0.44€ |
| M14 BB 065196 02294 | Board Binder Baskisiz | 47.93€ |
| M14 BB 065196 02294 BSK | Board Binder Baskili | 107.81€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **75-215€**

**Baskı Maliyet Etkisi:** Baskılı versiyon ~60€ ek maliyet getiriyor

---

## M14 URUN AILESI OZETI

```
M14 BANNER VE POSTER SISTEMLERI (73 urun)
├── BAN - Banner Cantalari (1)
│   └── Taşinabilir banth cantalari
├── BB - Board Binder / TRAP (13)
│   └── Lake kaplı MDF pano sistemleri
├── EB - Exhibition Banner (13)
│   └── Fuar ve etkinlik bannerlari
├── FRD - Frame Display (7)
│   └── Cerceveli gosterim sistemleri
└── PRJ - Özel Projeler (13)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
