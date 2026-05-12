# M06 - Broşür Standları Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Broşür ve Yerlkes Standları
**BOM Kayıtlı Ürün:** 123 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M06 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| BS | Broşür Stand | 86 |
| PRJ | Project (Özel) | 10 |
| SWP | Stand Wall Panel | 7 |
| BSH | Broşür Stand Hub | 6 |
| BSD | Broşür Stand Dual | 2 |
| BRTT | Broşür Totem | 2 |

### Ürün Kodlama Sistemi

```
M06 [TIP] [RAFA_SAYISI] [BOYUT] [KAPAK]
 │     │      │          │       │
 │     │      │          │       └─── Kapak tipi
 │     │      │          └─── Ebat
 │     │      └─── Raf sayisi (3=3 raf)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### BS - Broşür Stand (Ana Tip)
```
M06 BS 342 D
Klasik Broşür Stand 3 Raf x 2A4 Cift Tarafli
Maliyet: 50.76€

M06 BS 342 D
- 3 raf
- Her rafta 2xA4 boyutunda cep
- Cift taraflı kullanım
```

### BRTT - Broşür Totem
```
M06 BRTT10PKBA
Govde Totem Broşurluk 2 Yönlu Stand Siyah MDF Taban
Maliyet: 47.03€

M06 BRTT10PKBB
Akrilik Raf Seti Totem Broşurluk 2 Yönlu Icin
Maliyet: 17.48€
```
**Açıklama:** Totem formunda, 2 yönlü broşür/dergi standı

### SWP - Stand Wall Panel
```
M06 SWP
Duvar monte broşür paneli
```

---

## URUN DETAYLARI

### BS Serisi - Klasik Broşür Stand
```
M06 BS [RAF] [A4_ADEDI] [KAPAK]
          │        │         │
          │        │         └─── D=DB (plastik taban), S=SB (sac taban)
          │        └─── Raf basina A4 sayisi
          └─── Toplam raf sayisi
```

**Örnek:**
- `BS 342 D` = 3 raf, her raf 2xA4, plastik taban
- `BS 442 S` = 4 raf, her raf 2xA4, sac taban

### BRTT - Broşür Totem Serisi
```
M06 BRTT10PKBA
- Govde: Totem formunda govde
- Raf: 10 adet broşür cebi
- Taban: Siyah MDF
- Kurulum: 2 yönlü (back-to-back)

M06 BRTT10PKBB
- Akrilik ek raflar
- Totem govde uzerine ekleme
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDF:** Govde ve taban
- **MDFLAM:** Lake kaplı MDF yuzeyler
- **AKRILIK:** Raf yuzeyleri
- **DEMIR:** Taban ve destekler

### Yuzey Islemleri
- **BASKISIZ:** Ham yuzey
- **BASKILI:** Ozgast UV baskili yuzey
- **RAL:** Toz boya renkleri

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Brochure Holders** - Broşür tutucular
- **Magazine Racks** - Dergi standları
- **Totem Brochure Stands** - Totem broşür standları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M06) |
|---------|-------|------------|
| Raf kapasitesi | 6-10 broşür | 10-20 broşür |
| Malzeme | E6/EV1 eloksal | MDF + akrilik |
| Taban | Deco, Steel | MDF, sac |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M06 BRTT10PKBA | Govde Totem Broşurluk | 47.03€ |
| M06 BRTT10PKBB | Akrilik Raf Seti | 17.48€ |
| M06 BS 342 D | Klasik Broşür Stand | 50.76€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **75-100€**

---

## M06 URUN AILESI OZETI

```
M06 BROŞÜR STANDLARI (123 urun)
├── BS - Broşür Stand (86)
│   └── Klasik 3-4 rafli standlar
├── BRTT - Broşür Totem (2)
│   └── Totem formunda govde
├── SWP - Stand Wall Panel (7)
│   └── Duvar monte paneller
├── BSH - Broşür Stand Hub (6)
│   └── Hub/merkez sistemi
└── PRJ - Özel Projeler (10)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
