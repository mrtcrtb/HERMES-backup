# M17 - Yazı Tahtası ve Kağıt Tutucular Detaylı Analiz

**Ürün Grubu:** Yazı Tahtası, Sunum ve Kağıt Tutucular
**BOM Kayıtlı Ürün:** 218 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M17 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| CBF | Cellection Board Frame | 84 |
| CBDT | Cobaz Yazı Tahtası | 41 |
| WAP | Wall Panel | 39 |
| CBW | Collection Board Wall | 32 |
| SOVALE | Sovale (Yuvarlatılmış) | 6 |
| SWSD | Stand Wall Stand Dual | 6 |
| WAPSIF | Wall Panel Shingle | 6 |
| L | Line / Çizgi | 3 |

### Ürün Kodlama Sistemi

```
M17 [TIP] [BOYUT] [YON] [OZELLIK]
 │     │      │       │        │
 │     │      │       │        └─── Ek ozellikler
 │     │      │       └─── Y=yatay, D=dikey
 │     │      └─── Ebat/boyut kodu
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### CBDT - Cobaz Yazı Tahtası
```
M17 CBDT 030020
Masaustu Yazı Tahtasi 300x200mm Yatay/PRJ:02143
Maliyet: 0.99€

M17 CBDT 036020 0T
Masaustu Yazı Tahtasi 360x200mm Alt Taban Yok/PRJ:
Maliyet: 0.79€
```

### CBF - Collection Board Frame
```
M17 CBF
Cerceveli toplama/derleme panosu
```

### WAP - Wall Panel
```
M17 WAP
Duvar monte panel sistemi
```

---

## URUN DETAYLARI

### CBDT Serisi - Yazı Tahtası
```
M17 CBDT [EN]x[YUKSEKLIK] [YON] [TABAN]
              │            │        │
              │            │        └─── 0T=taban yok, T=taban var
              │            └─── Y=yatay, D=dikey
              └─── Ebat (mm)
```

**Boyutlar:**
- 300x200mm (A4 yaklaşık)
- 360x200mm
- 400x300mm
- 450x300mm (A3 yaklaşık)

### WAP - Duvar Paneli
```
M17 WAP
Duvar monte yazı/duyuru paneli
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDF:** Govde
- **MDFLAM:** Lake kaplı MDF yuzeyler
- **CAM:** Cam yuzeyli tahtalar
- **AKRILIK:** Akrilik komponentler

### Yuzey Islemleri
- **YAZILABİLİR:** Marker tahtası yuzeyi
- **MANYETİK:** Mıknatıs tutan yuzey
- **BASKILI:** UV dijital baskı

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Whiteboards** - Beyaz tahta sistemleri
- **Bulletin Boards** - Duyuru panelleri
- **Write-on Boards** - Yazılabilir paneller

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M17) |
|---------|-------|------------|
| Masaustu | Yok | Var |
| Manyetik | Secmeli | Standart |
| Boyut araligi | 60x90 - 90x120 | 30x20 - 45x30 |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M17 CBDT 030020 | Masaustu Yazı Tahtası | 0.99€ |
| M17 CBDT 036020 0T | Masaustu Yazı Tahtası (tabansız) | 0.79€ |

Tahmini satış fiyatı: Maliyet x 2.0-3.0 = **2-3€**

---

## M17 URUN AILESI OZETI

```
M17 YAZI TAHTASI VE KAGIT TUTUCU (218 urun)
├── CBDT - Cobaz Yazı Tahtası (41)
│   └── Masaustu ve portatif tahtalar
├── CBF - Collection Board Frame (84)
│   └── Cerceveli derleme panolari
├── WAP - Wall Panel (39)
│   └── Duvar monte paneller
├── CBW - Collection Board Wall (32)
│   └── Duvar derleme panolari
└── SOVALE - Sovale (6)
    └── Yuvarlatilmis koseli paneller
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
