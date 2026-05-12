# M26 - Özel Proje Standları Detaylı Analiz

**Ürün Grubu:** Müşteriye Özel Proje Bazlı Stand ve Teşhir Sistemleri
**BOM Kayıtlı Ürün:** 168 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M26 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PRJ | Project (Özel) | 168 |

### Ürün Kodlama Sistemi

```
M26 PRJ [KOD] [AÇIKLAMA]
 │      │     │          │
 │      │     │          └─── Proje açıklaması
 │      │     └─── Proje kodu
 │      └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### PRJ - Proje Bazlı Ürünler
```
M26 PRJ 03048 VT-187
Ahsap Stand VT-187 Beyaz Hus Dis:600x450x1818mm /1 Rafli
Maliyet: 70.33€

M26 PRJ 03085
Bilgisayar Masasi Portatif 430x1160x1445mm/RAL9005
Maliyet: 33.75€

M26 PRJ 03125
Kutulu Raf Stand 750x350x1550mm/RAL9005 Texture Siyah
Maliyet: 47.97€
```

---

## PROJE BAZLI ÜRÜNLER

### M26'nın Özelliği

M26 serisi, standart ürün ailelerine girmeyen müşteriye özel tasarımları içerir. Her ürün benzersizdir ve spesifik müşteri ihtiyaçlarına göre üretilir.

### Ürün Kategorileri

1. **Özel Teşhir Standları**
   - Mağaza içi özel tasarımlar
   - Fuarcılık için mobil standlar
   - Promosyonel ürün teşhirleri

2. **Mobil Çözümler**
   - Portatif masalar
   - Tekerlekli display standları
   - Katlanabilir sistemler

3. **Raf Sistemleri**
   - Özel boyutlu raflar
   - Modüler raf üniteleri
   - Duvar raf sistemleri

---

## URUN DETAYLARI

### VT Serisi
```
M26 PRJ [KOD] VT-[SERI]
                │       │
                │       └─── VT serisi numarası
                └─── Proje kodu
```

### Özel Boyutlu Ürünler
```
M26 PRJ [EBAT_KODU]
              │
              └─── Özel ebat kodu
```

**Örnek Ebatlar:**
- 600x450x1818mm (VT-187)
- 430x1160x1445mm (portatif masa)
- 750x350x1550mm (raf stand)

---

## MALZEME YAPISI

### Ana Malzemeler
- **AHŞAP:** Masif ahşap (kayın, huş)
- **MDF:** Orta yoğunluklu sunta
- **MDFLAM:** Lake kaplı MDF
- **ALU:** Alüminyum profiller
- **SAC:** Sac metal bileşenler

### Yuzey Islemleri
- **BASKISIZ:** Ham ahşap/metal
- **BASKILI:** UV dijital baskı
- **RAL9005:** Mat siyah toz boya
- **TEXTURE:** Doku yüzeyli

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Custom Projects** - Özel proje ürünleri
- **Bespoke Displays** - Müşteriye özel teşhir sistemleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M26) |
|---------|-------|------------|
| Ozel proje | Var | Var |
| Cesitlilik | Orta | Yuksek |
| Minimum adet | 1 | 1 |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M26 PRJ 03048 VT-187 | Ahsap Stand VT-187 | 70.33€ |
| M26 PRJ 03085 | Bilgisayar Masasi Portatif | 33.75€ |
| M26 PRJ 03125 | Kutulu Raf Stand | 47.97€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **55-140€**

---

## M26 URUN AILESI OZETI

```
M26 OZEL PROJE STANDLARI (168 urun)
└── PRJ - Proje Bazli Urunler (168)
    ├── VT Serisi: Ahsap teşhir standları
    ├── Portatif Masalar
    ├── Raf Standları
    └── Ozel Tasarimlar
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
