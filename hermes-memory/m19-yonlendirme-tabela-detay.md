# M19 - Yönlendirme ve Tabela Sistemleri Detaylı Analiz

**Ürün Grubu:** Yönlendirme Tabelaları, İşaretler ve Post Sistemi
**BOM Kayıtlı Ürün:** 445 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M19 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| DSY | Dis System Y | 226 |
| ASY | A System Y | 46 |
| Panel | Panel | 39 |
| PRJ | Project (Özel) | 24 |
| Post | Post / Direk | 21 |
| SFY | Stand Floor Y | 21 |
| SS | Stand System | 19 |
| DSP | Display System Post | 18 |

### Ürün Kodlama Sistemi

```
M19 [TIP] [OZELLIK] [BOYUT] [MALZEME/RENK]
 │     │      │         │            │
 │     │      │         │            └─── Malzeme veya renk
 │     │      │         └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### ALM - Alüminyum Yönlendirme
```
M19 ALM 04932 R7031
Yonlendirme 1,5MM Alüminyum RAL7031 200x240mm Beyaz
Maliyet: 1.31€
```

### ASP - Atlantic Sign Post
```
M19 ASP A D 1616
Atlantic Sign Cift Tarafli Duvara Dik 16x16 CM
Maliyet: 3.84€
```

### AST - Paslanmaz Yönlendirme
```
M19 AST 165x25 6
Yonlendirme Paslanmaz Levha 6mm Asit Indirme/165x25mm
Maliyet: 5.66€
```

---

## YONLENDIRME SISTEMLERI

### DSY - Dış Sistem Y
```
M19 DSY
Dis mekan yonlendirme sistemleri
```
**Kullanim Alanlari:**
- Alışveriş merkezleri
- Hastaneler
- Oteller
- Kurumsal binalar

### ASY - A Sistem Y
```
M19 ASY
Ic mekan A tipi yonlendirme sistemleri
```

---

## URUN DETAYLARI

### Yönlendirme Plakaları
```
M19 [TIP] [EBAT] [KALINLIK]
            │         │
            │         └─── Malzeme kalınlığı (1.5mm, 3mm, 6mm)
            └─── Plaka ebatı (mm)
```

### Post/Direk Sistemleri
```
M19 Post
Yonlendirme direkleri ve ayakları
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **ALU:** Alüminyum levha (1.5mm-3mm)
- **PASLANMAZ:** Paslanmaz çelik (INOX)
- **LAKE:** Toz boya kaplı yüzey
- **FOLYO:** Yapışkan folyo

### Yuzey Islemleri
- **RAL7031:** Açık gri (standart)
- **RAL9005:** Mat siyah
- **ASIT İNDİRME:** Paslanmaz yüzey işlemi

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Directional Signs** - Yön tabelaları
- **Post Systems** - Direk sistemleri
- **Directories** - Bilgilendirme tabelaları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M19) |
|---------|-------|------------|
| Kalınlık | 2-3mm | 1.5-6mm |
| Malzeme | Alüminyum | Alüminyum + paslanmaz |
| RAL secenekleri | 5-10 | 20+ |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M19 ALM 04932 R7031 | Yonlendirme 1.5mm ALU | 1.31€ |
| M19 ASP A D 1616 | Atlantic Sign 16x16 | 3.84€ |
| M19 AST 165x25 6 | Paslanmaz Levha 6mm | 5.66€ |

Tahmini satış fiyatı: Maliyet x 2.0-3.0 = **3-15€**

---

## M19 URUN AILESI OZETI

```
M19 YONLENDIRME VE TABELA (445 urun)
├── DSY - Dis Sistem Y (226)
│   └── Dis mekan yonlendirme sistemleri
├── ASY - A Sistem Y (46)
│   └── Ic mekan A tipi yonlendirmeler
├── Panel (39)
│   └── Panel yonlendirmeler
├── Post (21)
│   └── Direk sistemleri
├── SFY - Stand Floor Y (21)
│   └── Zemin standlı yonlendirmeler
└── SS - Stand System (19)
    └── Stand sistemleri
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
