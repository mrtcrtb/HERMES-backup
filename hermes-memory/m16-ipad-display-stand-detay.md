# M16 - iPad/Tablet Display Stand Detaylı Analiz

**Ürün Grubu:** iPad, Tablet ve Dijital Ekran Standları
**BOM Kayıtlı Ürün:** 16 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M16 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| CIP | iPad Column (Centro iPad) | 8 |
| EPADC | Extra Pad Column | 3 |
| IPDTBL | iPad Tablet | 3 |
| DPADS | Display Pad Stand | 1 |
| PRJ | Project (Özel) | 1 |

### Ürün Kodlama Sistemi

```
M16 [TIP] [ALT_TIP] [OZELLIK]
 │     │      │         │
 │     │      │         └─── Ozellik/Boyut
 │      └─── Alt tip
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### CIP - iPad Column Centro
```
M16 CIP
iPad Column Centro 1xDikme+Elma Taban Fisli RAL9005
Maliyet: 88.13€

M16 CIP BX
iPad Box Isiksiz /Kompozit Gri/PVC/Sac Taban Textur
Maliyet: 49.40€

M16 CIP BX D 0IP 02253
iPad Box LEDsiz Cift Tarafli EV1/iPad Kafasiz/Tabani
Maliyet: 27.80€
```

---

## URUN DETAYLARI

### CIP Serisi - iPad Column
```
M16 CIP [ALT_TIP] [OZELLIK]
            │          │
            │          └─── Renk/ozellik (BX=box, RAL9005=siyah)
            └─── Alt tip (CIP=column iPad)
```

**Alt Tipler:**
- **BX:** Box tipi (kutu)
- **D:** Dual/çift taraflı
- **OIP:** iPad kafalı/kafasız

### EPADC - Extra Pad Column
```
M16 EPADC
Ek tablet stand colon sistemi
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **KOMPOZIT:** Kompozit panel
- **PVC:** PVC govde
- **SAC:** Sac taban
- **ALU:** Alüminyum dikme/kolon

### Yuzey Islemleri
- **TEXTURE:** Doku yüzeyli
- **RAL9005:** Mat siyah toz boya
- **EV1:** Eloksal (alüminyum)

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **iPad/Tablet Stands** - Dijital cihaz standları
- **Digital Signage** - Dijital tabela standları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M16) |
|---------|-------|------------|
| iPad uyumluluk | Evet | Evet |
| Kafa secenegi | Kafali | Kafali + kafasiz |
| Tek/çift taraf | Her ikisi | Her ikisi |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M16 CIP | iPad Column Centro | 88.13€ |
| M16 CIP BX | iPad Box Isiksiz | 49.40€ |
| M16 CIP BX D 0IP | iPad Box Cift Tarafli | 27.80€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **45-175€**

---

## M16 URUN AILESI OZETI

```
M16 iPAD/TABLET DISPLAY STAND (16 urun)
├── CIP - iPad Column Centro (8)
│   └── Tek dikmeli iPad stand
├── EPADC - Extra Pad Column (3)
│   └── Ek tablet stand sistemleri
├── IPDTBL - iPad Tablet (3)
│   └── Tablet ozel standlar
└── PRJ - Özel Projeler (1)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
