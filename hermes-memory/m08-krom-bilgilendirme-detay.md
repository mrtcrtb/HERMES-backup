# M08 - Krom Bilgilendirme Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Krom Bilgilendirme ve Info Board Sistemleri
**BOM Kayıtlı Ürün:** 16 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M08 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PFSS | Profil Frame Snap Stand | 9 |
| MBC | Metal Bilgi Board Chrome | 2 |
| PSCSD | Print Stand Chrome Stand Dual | 2 |
| PSCSS | Print Stand Chrome Stand Single | 2 |
| PFRS | Profil Frame Rondo Stand | 1 |

### Ürün Kodlama Sistemi

```
M08 [TIP] [OZELLIK] [BOYUT] [KAPAK]
 │     │      │        │       │
 │     │      │        │       └─── Kapak/renk
 │     │      │        └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### MBC - Metal Bilgi Board Chrome
```
M08 MBC 030021
Krom InfoBoard A4 Yatay
Maliyet: 46.73€

M08 MBC 042030
Krom InfoBoard A3 Yatay
Maliyet: 58.90€
```
**Açıklama:** Dekoratif krom kaplama, A4/A3 boyutlarında bilgi panosu

### PFRS - Profil Frame Rondo Stand
```
M08 PFRS C32 100050D CPx
Krom Cerceve Rondo T.T 32 Distan Disa:1000x500mm
Maliyet: 11.20€
```
**Açıklama:** 32mm profil, 1000x500mm dıştan dışa ölçü, krom kaplama

### PFSS - Profil Frame Snap Stand
```
M08 PFSS
Krom snap frame sistemi
```

---

## URUN DETAYLARI

### MBC Serisi - Krom InfoBoard
```
M08 MBC [BOYUT] [YON]
           │        │
           │        └─── Y=yatay, D=dikey
           └─── Boyut kodu (030021=A4 yatay, 042030=A3 yatay)
```

**Boyut Kodlari:**
- 030021: A4 yatay (210x297mm → 300x210mm kodlanmis)
- 042030: A3 yatay (297x420mm → 420x300mm kodlanmis)

### PFRS Serisi - Krom Cerceve Rondo
```
M08 PFRS C[DERINLIK] [EN]x[YUKSEKLIK]D [KAPAK]
                    │              │        │
                    │              │        └─── Dekoratif kapak
                    │              └─── Distan dista boyut
                    └─── Cerceve derinligi (32=32mm)
```

---

## MALZEME YAPISI

### Krom Kaplama
- **KROM:** Dekoratif krom kaplama (crNi esligi)
- **INOX:** Paslanmaz celik (M08'ta yok, referans)

### Ana Malzemeler
- **ALU:** Alüminyum profil
- **SAC:** Sac metal bileşenler

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Chrome Infoboards** - Krom kaplama bilgi panoları
- **Chrome Poster Frames** - Krom çerçeveler

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M08) |
|---------|-------|------------|
| Kaplama | E6/EV1 eloksal | Krom kaplama |
| Profil | 20-32mm | 32mm |
| Kullanim | Ic mekan | Ic mekan |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M08 MBC 030021 | Krom InfoBoard A4 Yatay | 46.73€ |
| M08 MBC 042030 | Krom InfoBoard A3 Yatay | 58.90€ |
| M08 PFRS C32 100050D CPx | Krom Cerceve 1000x500 | 11.20€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **70-120€**

---

## M08 URUN AILESI OZETI

```
M08 KROM BILGILENDIRME (16 urun)
├── MBC - Metal Bilgi Board Chrome (2)
│   └── Krom kaplama info panolar
├── PFSS - Profil Frame Snap Stand (9)
│   └── Snap frame krom sistemler
├── PFRS - Profil Frame Rondo Stand (1)
│   └── Rondo koseli krom cerceveler
└── PSCSD/PSCSS - Print Stand Chrome (4)
    └── Krom tabanli print standlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
