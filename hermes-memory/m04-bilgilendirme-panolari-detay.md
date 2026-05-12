# M04 - Bilgilendirme Panoları Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Bilgilendirme Panoları (Menu Board, Info Board)
**BOM Kayıtlı Ürün:** 185 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M04 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| MBS | Menu Board Stand | 31 |
| MBSI | Menu Board Stand Info | 18 |
| MBR | Menu Board Rondo | 14 |
| MB | Menu Board | 13 |
| MB2NBS | Menu Board 2 Normal Base Stand | 11 |
| DMSR | DeMonte Menu Board Stand Rondo | 10 |
| MB2S | Menu Board 2 Stand | 9 |
| GMPS | GMP Stand | 7 |
| GMP | GMP | 6 |
| MBRI | Menu Board Rondo Info | 6 |
| RBMB | Ringbinder Menu Board | 6 |
| DMSD | DeMonte Stand Dual | 4 |
| DMS | DeMonte Stand | 1 |

### Ürün Kodlama Sistemi

```
M04 [TIP] [OZELLIK] [BOYUT] [KAPAK] [TABAN] [RENK]
 │     │      │        │       │      │      │
 │     │      │        │       │      │      └─── RAL kodu (R7040, R9005 vb.)
 │     │      │        │       │      └─── Taban tipi (SB=sac, DB=plastik)
 │     │      │        │       └─── Kapak tipi (WP, TC vb.)
 │     │      │        └─── Boyut
 │     │      └─── Ozellik (25=gonye, E=tek ayakli vb.)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### MBS - Menu Board Stand
```
M04 DMS 25 A2 WP BR R7040
Dik MBS Gonye 25 lik A2 WP /Q25 Demir Borulu /Yere Gomm
Maliyet: 9.69€
```

### DMSD - DeMonte Menu Board Stand Dual
```
M04 DMSD 25E 021030 SB
MenuBoard Dik Gonye Tek Ayakli Cift Tarafli A4 Sac Taban
Maliyet: 14.31€

M04 DMSD 25E 030042 SB
MenuBoard Dik Gonye Tek Ayakli Cift Tarafli A3 Dikey
Maliyet: 17.97€
```

### MBR - Menu Board Rondo
```
M04 DMSR 25 1A3 DB
DeMonte MBR 1ad x Rondo cerceve 25 lik 1xA3 Plastik Taban
Maliyet: 14.39€
```

---

## SAMET KARŞILAŞTIRMASI

SAMET katalogunda M04'e benzer urunler:
- **Infoboards** - Bilgilendirme panolari
- **Menu Boards** - Menü panolari
- **Ringbinder Information Stand** - Hibrit sistemler

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M04) |
|---------|-------|-------------|
| Kapi tipi | Snap frame | Govde sistemi |
| Malzeme | E6/EV1 eloksal | Alüminyum profil + sac |
| Taban | Deco, Steel base | Sac, Plastik |

---

## MALIYET DAGILIMI

Ornek urun BOM maliyeti: 9.69€ - 18.72€
- Sac ve profil malzemeleri
- Demir boru (Q25)
- Yuzey islemleri (toz boya, eloksal)

---

## M04 URUN AILESI OZETI

```
M04 BILGILENDIRME PANOLARI (185 urun)
├── MBS - Menu Board Stand (31)
│   └── Ayakli menu board sistemi
├── MBR - Menu Board Rondo (14)
│   └── Yuvarlak koseli rondo sistemi
├── DMSR - DeMonte MBR (10)
│   └── Sökulebilir tasarim
├── DMSD - DeMonte Stand Dual (4)
│   └── Cift tarafli sökülebilir
└── RBMB - Ringbinder Menu Board (6)
    └── Hibrit sistem
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
