# M05 - Combo Display Stand Ürün Ailesi Detaylı Analiz

**Ürün Grubu:** Kombinasyonlu Teşhir Standları
**BOM Kayıtlı Ürün:** 227 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M05 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PSRD | Print Stand Rondo Display | 31 |
| PSSD | Print Stand Stand Display | 31 |
| PSRS | Print Stand Rondo Stand | 24 |
| PSSS | Print Stand Stand Stand | 19 |
| PSR1 | Print Stand Rondo 1 | 18 |
| PRJ | Project (Özel) | 15 |
| PS | Print Stand | 15 |
| PSID | Print Stand Info Display | 13 |

### Ürün Kodlama Sistemi

```
M05 [TIP] [BOYUT] [MALZEME] [PRJ_KOD]
 │     │      │        │         │
 │     │      │        │         └─── Proje kodu
 │     │      │        └─── Malzeme (A306=kayin, A351=hus)
 │     │      └─── Ebat (08221800=822x1800mm)
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### DCS - Combo Stand
```
M05 DCS 08221800 A306 01045
Combo Stand 822x1800mm Kayin/30mm Tabanli
Maliyet: 59.28€

M05 DCS 08221800 A351 01054
Combo Stand 822x1800mm Hus/30mm Tabanli
Maliyet: 59.28€
```
**Açıklama:** Ahşap malzemeli, 30mm taban kalınlığında, 822mm genişlik x 1800mm yükseklik

### DMD - Delta MenuBoard Display
```
M05 DMD 050070 HRK
Delta MenuBoard Cift Tarafli B2 Hareketli Isikli
Maliyet: 49.89€
```
**Açıklama:** Delta formunda, ışıklı (HRK=ışıklı), hareketli tabanlı

---

## URUN TIPI DETAYLARI

### PSRD / PSSD Serisi
```
PSRD = Print Stand Rondo Display
PSSD = Print Stand Stand Display
```
- Rondo: Yuvarlak köşe profil
- Stand: Dikey ayak sistemi
- Malzeme seçenekleri: A306 (kayın), A351 (huş)
- Ebatlar: 08221800 (822x1800mm), benzeri boyutlar

### PRJ - Özel Proje Ürünleri
```
M05 PRJ 03085 VT-195
```
- Müşteriye özel tasarımlar
- Standart dışı ebatlar
- Özel malzeme ve yüzey işlemleri

---

## MALZEME YAPISI

### Ahşap Malzemeler (Sheet3'e göre)
- **A306:** Kayın (Kayın ağacı, dayanıklı)
- **A351:** Huş (Huş ağacı, açık renk)
- **MDF:** Orta yoğunluklu sunta
- **MDFLAM:** Lake kaplı MDF

### Metal Malzemeler
- **SAC:** Sac metal bileşenler
- **ALU:** Alüminyum profiller

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer ürünler:
- **Display Stands** - Teşhir standları
- **Print/Panel Stands** - Baskılı panel standları

### Teknik Karşılaştırma

| Özellik | SAMET | ORES (M05) |
|---------|-------|------------|
| Malzeme | E6/EV1 eloksal | Ahşap + metal kombinasyonu |
| Taban | Deco base | 30mm kalın taban |
| Yukseklik | 1500-2000mm | 1800mm standart |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M05 DCS 08221800 A306 | Combo Stand Kayın | 59.28€ |
| M05 DMD 050070 HRK | Delta MenuBoard Isikli | 49.89€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **95-120€**

---

## M05 URUN AILESI OZETI

```
M05 COMBO DISPLAY STAND (227 urun)
├── PSRD/PSSD - Print Stand Rondo/Stand (62)
│   └── Ayakli yazı/panel standı
├── PSRS/PSSS - Print Stand Serisi (43)
│   └── Standart formlu standlar
├── DCS - Combo Stand
│   └── Ahşap-metal kombinasyonu
├── DMD - Delta MenuBoard (15)
│   └── Delta formlu ışıklı sistem
└── PRJ - Özel Projeler (15)
    └── Müşteriye özel tasarımlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
