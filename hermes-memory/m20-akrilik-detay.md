# M20 - Akrilik ve Plastik Levha Detaylı Analiz

**Ürün Grubu:** Akrilik Levhalar, Plastik Malzemeler ve Kesim Parçalar
**BOM Kayıtlı Ürün:** 514 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M20 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PRJ | Project (Özel) | 149 |
| AKR | Akrilik | 66 |
| LH | Levha (Sheet) | 50 |
| LHI | Levha İşlemeli | 35 |
| ACT | Akrilik | 31 |
| BHE | Bant Hortum | 30 |
| LHV | Levha Özel | 25 |
| AK | Akrilik Kenar | 21 |

### Ürün Kodlama Sistemi

```
M20 [TIP] [KALINLIK] [EBAT] [YÜZEY]
 │     │       │         │        │
 │     │       │         │        └─── BY=beyaz, SJ=seffaf vb.
 │     │       │         └─── Ebat
 │     │       └─── Kalınlık (mm)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### AC - Akrilik
```
M20 AC 4 A3 BY DJT
Akrilik 4MM Beyaz A3(297x420mm) / Uzeri UV Dijital Baski
Maliyet: 3.57€

M20 ACL 10 00957
Akrilik 10MM Seffaf U Tipi 280x220x65mm PRJ:00957
Maliyet: 5.36€

M20 ACL 10 Q600
Akrilik Q600mm 10mm +Q70mm 5mm Seffaf Akrilik
Maliyet: 21.08€
```

### LH - Levha
```
M20 LH
Akrilik/pleksiglas levha (standart)
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **AKRILIK:** Polimetil metakrilat (PMMA)
- **PLEXIGLASS:** Ticari akrilik marka
- **XT:** Extra sert akrilik

### Kalınlık Seçenekleri
- **2mm:** İnce levha
- **3mm:** Standart
- **4mm:** Orta kalın
- **5mm:** Kalın
- **8mm:** Çok kalın
- **10mm:** Endüstriyel

### Renk/Yüzey Seçenekleri
- **BY:** Beyaz
- **SJ:** Şeffaf (saydam)
- **DJT:** Dijital baskılı
- **BU:** Mavi
- **Sİ:** Siyah

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Acrylic Sheets** - Akrilik levhalar
- **Plastic Materials** - Plastik malzemeler
- **Cut Pieces** - Kesim parçaları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M20) |
|---------|-------|------------|
| Kalınlık | 2-6mm | 2-10mm |
| Renk secenekleri | 5-10 | 20+ |
| UV baskı | Secmeli | Standart |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M20 AC 4 A3 BY DJT | Akrilik 4mm A3 Beyaz Baskili | 3.57€ |
| M20 ACL 10 00957 | Akrilik 10mm U Tipi | 5.36€ |
| M20 ACL 10 Q600 | Akrilik 10mm Yuvarlak | 21.08€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.5 = **5-50€**

---

## M20 URUN AILESI OZETI

```
M20 AKRILIK VE PLASTIK LEVHA (514 urun)
├── AC - Akrilik Combi (66)
│   └── Kesilmis boyutlu akrilikler
├── ACL - Akrilik Levha (31)
│   └── Standart levha urunleri
├── LH - Levha (50)
│   └── Genel levha malzemeleri
├── LHI - Levha Isleme (35)
│   └── Isleme yapilmis parcalar
├── BHE - Bant Hortum (30)
│   └── Bant/boru tipi akrilikler
└── PRJ - Ozel Projeler (149)
    └── Müşteriye özel kesimler
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
