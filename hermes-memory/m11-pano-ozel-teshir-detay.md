# M11 - Panolar ve Özel Teşhir Sistemleri Detaylı Analiz

**Ürün Grubu:** Pano, Kanopi, Özel Teşhir ve POP Ürünleri
**BOM Kayıtlı Ürün:** 119 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M11 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| Pano | Pano (genel) | 73 |
| ORM | Orme (Örgülü) | 24 |
| POPC | POP Display Chrome | 8 |
| ORTX | Orme Tex | 3 |
| KNP | Kanopi Masa | 2 |
| PanoTEX | Pano Texture | 2 |
| POP | POP Display | 2 |
| MAGGI | Maggi Teşhir | 1 |

### Ürün Kodlama Sistemi

```
M11 [TIP] [OZELLIK] [BOYUT] [RENK/MALZEME]
 │     │      │         │         │
 │     │      │         │         └─── Renk veya malzeme kodu
 │     │      │         └─── Ebat
 │     │      └─── Ozellik veya tip
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### KNP - Kanopi Masa
```
M11 KNP DT 146x78x84
Katlanir Kanopi Masa Dis Olcu:1460x780xH:837mm
Maliyet: 129.34€

M11 KNP DT 80x80x70
Katlanir Kanopi Masa 800x800xH:700mm
Maliyet: 119.29€
```
**Açıklama:** Dış mekan kullanımına uygun, katlanabilir kanopi sistemli masalar

### MAGGI - Maggi Teşhir Stand
```
M11 MAGGI 01046
Maggi Teşhir Stand /Tekerlekli/Baskili/2xCantali
Maliyet: 213.95€
```
**Açıklama:** Özel proje bazlı, tekerlekli, baskılı, 2 çantalı teşhir standı

### POPC - POP Display Chrome
```
M11 POPC
POP Display Krom kaplama sistemler
```

---

## URUN DETAYLARI

### Pano Serisi (73 urun)
```
M11 Pano [BOYUT] [MALZEME]
          │         │
          │         └─── Malzeme (MDF, mdf, ahsap vb.)
          └─── Ebat
```

**Kullanim Alanlari:**
- Perakende mağazalar
- Ofis mekanları
- Fuaye ve lobby alanları

### ORM - Orme (Örgülü Sistem)
```
M11 ORM
Orgulu yuzey sistemi (24 urun)
```
**Açıklama:** Örgülü/s椒網 yuzeyli panolar, dekoratif duvar uygulamaları

---

## MALZEME YAPISI

### Ana Malzemeler
- **MDF:** Govde ve taban
- **MDFLAM:** Lake kaplı MDF
- **ALU:** Alüminyum profiller
- **SAC:** Sac metal bileşenler
- **AHŞAP:** Masif ahşap bileşenler

### Yuzey Islemleri
- **BASKISIZ:** Ham yuzey
- **BASKILI:** UV dijital baskı
- **TEXTURE:** Doku yüzeyli
- **RAL:** Toz boya renkleri

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **POP Displays** - Nokta satış displays
- **Kanopi Systems** - Kanopi sistemleri
- **Pano/Board** - Pano urunleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M11) |
|---------|-------|------------|
| KNP serisi | Yok | Var (kanopi masalar) |
| ORM serisi | Yok | Var (örgülü sistem) |
| MAGGI | Yok | Var (özel proje) |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M11 KNP DT 146x78x84 | Katlanir Kanopi Masa | 129.34€ |
| M11 KNP DT 80x80x70 | Katlanir Kanopi Masa Kucuk | 119.29€ |
| M11 MAGGI 01046 | Maggi Teşhir Stand | 213.95€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **200-430€**

---

## M11 URUN AILESI OZETI

```
M11 PANO VE OZEL TEŞHIR (119 urun)
├── Pano - Pano urunleri (73)
│   └── Genel pano sistemleri
├── ORM - Orme (24)
│   └── Orgulu dekoratif panolar
├── POPC - POP Display Chrome (8)
│   └── POP malzemeli krom sistemler
├── KNP - Kanopi Masa (2)
│   └── Dis mekan kanopi masalar
├── PanoTEX - Pano Texture (2)
│   └── Doku yuzeyli panolar
└── MAGGI - Maggi Teşhir (1)
    └── Ozel proje (tekerlekli, cokfunc)
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
