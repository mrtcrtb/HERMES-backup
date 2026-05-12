# M15 - Germe Akrilik Sistemler Detaylı Analiz

**Ürün Grubu:** Germe Akrilik Poster/Panel Tutucular
**BOM Kayıtlı Ürün:** 16 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M15 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| GPSE | Germe Plastik Ekran | 7 |
| GPSA | Germe Plastik A | 6 |
| GPSC | Germe Plastik C | 2 |
| GPSL | Germe Plastik L | 1 |

### Ürün Kodlama Sistemi

```
M15 [TIP] [BOYUT] [EK]
 │     │      │       │
 │     │      │       └─── Ek aparats
 │     │      └─── Boyut kodu
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### GPSA - Germe Plastik A
```
M15 GPSA 2130
Germe Akrilik A4 Dikey + Krom Tutucu Aparatli
Maliyet: 4.16€

M15 GPSA 2130 MFS 04622
Germe Akrilik A4 Dikey + Krom Tutucu Aparatli + MFS
Maliyet: 14.00€

M15 GPSA 3021
Germe Akrilik A4 Yatay + Krom Tutucu Aparatli
Maliyet: 4.07€
```
**Açıklama:** A4 boyutunda germe akrilik panel, krom tutucu aparat ile birlikte

### GPSE - Germe Plastik Ekran
```
M15 GPSE
Germe plastik ekran sistemleri
```

---

## GERME AKRILIK SISTEMI

### Nasıl Çalışır?

Germe akrilik sistemler, baskılı veya boş akrilik panellerin gerdirilerek bir çerçeveye tutturulmasını sağlar. Temiz görünüm ve kolay afiş değişimi avantajları sunar.

### Boyut Seçenekleri
- **A4 Dikey:** 210x297mm
- **A4 Yatay:** 297x210mm
- **A3, A5** ve diğer boyutlar

---

## URUN DETAYLARI

### GPSA Serisi
```
M15 GPSA [BOYUT_KODU] [EK]
             │           │
             │           └─── MFS, tutucu vb.
             └─── 2130=A4 dikey, 3021=A4 yatay
```

**Aksesuar Seçenekleri:**
- **Krom Tutucu:** Standart krom kaplama tutucu
- **MFS:** Extra aparats/kits
- **Duvar:** Duvar montaj aparats

---

## MALZEME YAPISI

### Ana Malzemeler
- **AKRILIK:** Şeffaf akrilik panel (2-4mm)
- **KROM:** Krom kaplama tutucu aparat
- **ALU:** Alüminyum germe profili

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Strech Acrylic Displays** - Germe akrilik sistemler
- **Snap Frame Acrylic** - Snap frame akrilik paneller

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M15) |
|---------|-------|------------|
| Kalınlık | 3-5mm | 2-4mm |
| Tutucu | Alüminyum | Krom |
| Boyut | A4-A2 | A4-A3 |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M15 GPSA 2130 | Germe Akrilik A4 Dikey | 4.16€ |
| M15 GPSA 3021 | Germe Akrilik A4 Yatay | 4.07€ |
| M15 GPSA 2130 MFS 04622 | Germe Akrilik + MFS | 14.00€ |

Tahmini satış fiyatı: Maliyet x 2.0-3.0 = **8-28€**

---

## M15 URUN AILESI OZETI

```
M15 GERME AKRILIK SISTEMLER (16 urun)
├── GPSA - Germe Plastik A (6)
│   └── A4 boyutunda germe akrilik
├── GPSE - Germe Plastik Ekran (7)
│   └── Genis ekran germe sistemleri
├── GPSC - Germe Plastik C (2)
│   └── C tipi kesitli sistemler
└── GPSL - Germe Plastik L (1)
    └── L tipi kesitli sistemler
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
