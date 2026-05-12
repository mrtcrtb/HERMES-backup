# M07 - Dinamik Broşür Standları Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Dinamik Broşür Standları ve Raf Sistemleri
**BOM Kayıtlı Ürün:** 96 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M07 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| SP | Stand Profile / Profil Stand | 23 |
| DPR1 | Dinamik Print Raf 1 | 14 |
| MD | Masa Display | 14 |
| DB | Dinamik Broşür | 9 |
| DPR2 | Dinamik Print Raf 2 | 8 |
| DBA | Dinamik Broşür A | 7 |
| DPS1 | Dinamik Print Stand 1 | 6 |
| PRJ | Project (Özel) | 6 |

### Ürün Kodlama Sistemi

```
M07 [TIP] [A4_ADEDI] [YON] [MALZEME] [EK]
 │     │      │        │      │        │
 │     │      │        │      │        └─── Ek ozellikler
 │     │      │        │      └─── Malzeme (YM=yem, OM=on metal)
 │     │      │        └─── Yön (Y=yatay, D=dikey)
 │     │      └─── A4 cep sayisi
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### DB - Dinamik Broşür
```
M07 DB 2A4 YM
Dinamik Broşür Stand 2xA4 Yan Metal Raf
Maliyet: 31.21€

M07 DB 2A4 YM 1A3 OM 1393
Dinamik Broşür Stand 2xA4 Yan Metal Raf 1xA3 On Metal
Maliyet: 35.62€

M07 DB 3A3 OM
Dinamik Broşür Stand 3xA3 On Metal Raf
Maliyet: 34.99€
```

### MD - Masa Display
```
M07 MD
Masa üstü display standı
```

### SP - Stand Profile
```
M07 SP
Profil stand sistemi
```

---

## URUN DETAYLARI

### DB Serisi - Dinamik Broşür Stand

**Kodlama:**
```
M07 DB [A4_ADEDI] [YON] [MALZEME] [EK]
           │        │      │        │
           │        │      │        └─── Ek raf veya ek ozellikler
           │        │      └─── YM (yan metal), OM (on metal)
           │        └─── Y (yatay), D (dikey)
           └─── A4 cep sayisi (2A4, 3A3, 4A4 vb.)
```

**Malzeme Secenekleri:**
- **YM:** Yan Metal raf
- **OM:** Ön Metal raf
- **Kombinasyon:** Hem yan hem ön metal raf

**Ornek:**
- `DB 2A4 YM` = 2 adet A4 cep, yan metal raflı
- `DB 3A3 OM` = 3 adet A3 cep, ön metal raflı
- `DB 2A4 YM 1A3 OM` = 2xA4 + 1xA3 kombinasyon

---

## MALZEME YAPISI

### Metal Malzemeler
- **SAC:** Sac metal bileşenler
- **ALU:** Alüminyum profiller
- **KROM:** Krom kaplama

### Yuzey Islemleri
- **BASKISIZ:** Ham metal
- **BASKILI:** UV dijital baskı
- **KROM:** Dekoratif krom kaplama

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Dynamic Brochure Stands** - Ayarlanabilir broşür standları
- **Adjustable Racks** - Degisken raf sistemleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M07) |
|---------|-------|------------|
| Raf ayarı | Sabit | Degisken |
| Cep sayisi | 2-4 | 2-6 |
| Yön secenegi | Tek yön | Yatay + dikey |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M07 DB 2A4 YM | Dinamik Broşür 2xA4 Yan Metal | 31.21€ |
| M07 DB 2A4 YM 1A3 OM | Dinamik Broşür Kombinasyon | 35.62€ |
| M07 DB 3A3 OM | Dinamik Broşür 3xA3 On Metal | 34.99€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **50-70€**

---

## M07 URUN AILESI OZETI

```
M07 DİNAMİK BROŞÜR STAND (96 urun)
├── DB - Dinamik Broşür (9)
│   └── Ayarlanabilir metal raf sistemi
├── DPR1/DPR2 - Dinamik Print Raf (22)
│   └── Print malzemeli raflar
├── MD - Masa Display (14)
│   └── Masa üstü teşhir
├── SP - Stand Profile (23)
│   └── Profil tabanlı standlar
└── PRJ - Özel Projeler (6)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
