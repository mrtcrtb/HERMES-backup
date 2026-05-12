# M22 - Vitrifiye ve Ayna Sistemleri Detaylı Analiz

**Ürün Grubu:** Vitrifiye (Seramik), Ayna ve Aksesuar Sistemleri
**BOM Kayıtlı Ürün:** 235 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M22 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PRJ | Project (Özel) | 70 |
| VBR | Vitro Bardağı Rafı | 51 |
| VFRD | Vitro Fırın Rafı Display | 31 |
| DMSS | Deko Mdf Stand System | 9 |
| DMAC | Deko Mdf Ayna Cephane | 8 |
| VDOOR | Vitro Kapak | 8 |
| DMSR | Deko Mdf Stand Rondo | 7 |
| PANO | Pano | 7 |

### Ürün Kodlama Sistemi

```
M22 [TIP] [OZELLIK] [BOYUT] [YÜZEY]
 │     │      │         │        │
 │     │      │         │        └─── Yuzey islemi
 │     │      │         └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### AC - Akrilik Kıvrımlı
```
M22 AC L 5 BLK
Akrilik L Kivrimli 5MM Siyah /acinim:149x770mm/
Maliyet: 3.69€

M22 AC L 5 WH
Akrilik L Kivrimli 5MM Beyaz /acinim:149x770mm/
Maliyet: 4.68€

M22 AC L 5 WH AO
Akrilik L Kivrimli 5MM Beyaz /acinim:149x770mm/APLASTIK
Maliyet: 4.70€
```

### VBR - Vitro Bardağı Rafı
```
M22 VBR
Vitro bardağı saklama rafı sistemleri
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **AKRILIK:** Şeffaf/mat akrilik
- **MDF:** Orta yoğunluklu sunta
- **MDFLAM:** Lake kaplı MDF
- **ALU:** Alüminyum profiller

### Yuzey Islemleri
- **BASKISIZ:** Ham
- **BASKILI:** UV dijital baskı
- **LAMINE:** Melamin kaplı

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Acrylic Displays** - Akrilik teşhir malzemeleri
- **Kitchen Displays** - Mutfak teşhir sistemleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M22) |
|---------|-------|------------|
| L kivrimli | Yok | Var |
| Vitro aksesuar | Yok | Var (VBR, VFRD) |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M22 AC L 5 BLK | Akrilik L Kivrimli Siyah | 3.69€ |
| M22 AC L 5 WH | Akrilik L Kivrimli Beyaz | 4.68€ |

Tahmini satış fiyatı: Maliyet x 2.0-3.0 = **7-14€**

---

## M22 URUN AILESI OZETI

```
M22 VITRIFIYE VE AKRILIK (235 urun)
├── VBR - Vitro Bardagi Rafi (51)
│   └── Mutfak aksesuar raf sistemleri
├── VFRD - Vitro Firin Rafi Display (31)
│   └── Fırın rafı gosterim sistemleri
├── VDOOR - Vitro Kapak (8)
│   └── Fırın kapağı aksesuarları
├── DMSS/DMAC/DMSR - Deko Mdf Sistem (24)
│   └── Dekoratif MDF sistemleri
└── AC - Akrilik Kivrimli
    └── L tipi kivrimli akrilikler
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
