# M12 - Bariyer Sistemleri Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Bariyer, Kordon ve Yönlendirme Sistemleri
**BOM Kayıtlı Ürün:** 47 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M12 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| BR | Bariyer | 29 |
| CF | Cafe (Cafe Bariyer) | 13 |
| PRJ | Project (Özel) | 4 |
| BRSD | Bariyer Stand Dual | 1 |

### Ürün Kodlama Sistemi

```
M12 [TIP] [ALT_TIP] [BOYUT] [RENK/MALZEME]
 │     │      │        │         │
 │     │      │        │         └─── Renk veya malzeme kodu
 │     │      │        └─── Ebat
 │     │      └─── Alt tip (AKOR, CH, A4D, A4Y vb.)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### BR - Bariyer
```
M12 BR AKOR 04157
Bariyer Akordiyon Tekerlekli 400X2400X1210mm /Direkli
Maliyet: 44.11€

M12 BR CH A4D
Bariyer A4(21x30) Dikey Kromajli Alinlik
Maliyet: 18.31€

M12 BR CH A4Y
Bariyer A4(30x21) Yatay Kromajli Alinlik
Maliyet: 13.84€
```

### CF - Cafe Bariyer
```
M12 CF
Kafe bariyeri sistemleri
```
**Açıklama:** Cafe, restoran ve benzeri alanlarda kordon/istenek sistemi

---

## URUN DETAYLARI

### BR Serisi - Bariyer
```
M12 BR [ALT_TIP] [BOYUT]
          │         │
          │         └─── Ebat
          └─── Alt tip
```

**Alt Tipler:**
- **AKOR:** Akordiyon tip (katlanabilir)
- **CH:** Alınlık tipi (cephane/table vb.)
- **A4D:** A4 dikey
- **A4Y:** A4 yatay

### BRSD - Bariyer Stand Dual
```
M12 BRSD
Bariyer stand cift tarafli
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **PASLANMAZ:** Paslanmaz çelik (krom/nikel alaşımlı)
- **KROM:** Krom kaplama
- **DEMIR:** Demir/çelik

### Yuzey Islemleri
- **KROMAJ:** Dekoratif krom kaplama
- **İNOX:** Paslanmaz çelik
- **BASKILI:** UV baskılı yüzey

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Barrier Systems** - Bariyer sistemleri
- **Queue Management** - Sıra yönetimi
- **Cafe Barriers** - Cafe bariyerleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M12) |
|---------|-------|------------|
| Kromaj | E6/EV1 eloksal | Krom kaplama |
| Akordiyon | Var | Var |
| Cafe serisi | Var | Var |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M12 BR AKOR 04157 | Bariyer Akordiyon | 44.11€ |
| M12 BR CH A4D | Bariyer A4 Dikey Krom | 18.31€ |
| M12 BR CH A4Y | Bariyer A4 Yatay Krom | 13.84€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **25-70€**

---

## M12 URUN AILESI OZETI

```
M12 BARİYER SISTEMLERI (47 urun)
├── BR - Bariyer (29)
│   ├── AKOR: Akordiyon tipi (katlanabilir)
│   ├── CH: Kromajli alinlik
│   └── A4D/A4Y: A4 boyutlu paneller
├── CF - Cafe Bariyer (13)
│   └── Cafe/restoran kordon sistemleri
└── PRJ - Özel Projeler (4)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
