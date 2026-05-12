# M21 - Pylon ve Şemsiye Sistemleri Detaylı Analiz

**Ürün Grubu:** Pylon (Dikilitaş), Şemsiye ve Dış Mekan Tabela Sistemleri
**BOM Kayıtlı Ürün:** 106 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M21 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PYLON | Pylon / Dikilitaş | 92 |
| DOME | Dome / Şemsiye | 6 |
| KNP | Kanopi | 5 |
| PRJ | Project (Özel) | 3 |

### Ürün Kodlama Sistemi

```
M21 [TIP] [OZELLIK] [BOYUT] [MALZEME]
 │     │      │         │          │
 │     │      │         │          └─── Malzeme/Renk
 │     │      │         └─── Ebat
 │     │      └─── Ozellik
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### DOME - Şemsiye/Dome
```
M21 DOME 12F
Shelter Dome 3V 5/9 Kupsel Yaricap 12 Foot Borulu
Maliyet: 159.97€

M21 DOME 12F SET PVC ONLINE
Shelter Dome 3V 5/9 Kupsel Yaricap 12 Foot Borulu SET PVC Online
Maliyet: 349.35€

M21 DOME 12F SET TUL ONLINE
Shelter Dome 3V 5/9 Kupsel Yaricap 12 Foot Borulu SET TUL Online
Maliyet: 289.49€
```

### PYLON - Dikilitaş
```
M21 PYLON
Dis mekan pylon tabela sistemleri
```

---

## DOME SISTEMI

### Dome Nedir?

Dome (şemsiye/küresel), 3V 5/9 konfigürasyonunda geometrik şemsiye sistemleridir. 

### Konfigürasyon
- **3V:** 3 vertices (3 köşe)
- **5/9:** 5 triangles / 9 panels (5 üçgen / 9 panel)

### Boyut
- **12 Foot:** ~3.65 metre çap

### Malzeme Seçenekleri
- **PVC:** PVC kumaş örtü
- **TÜL:** Tül/neopren örtü
- **ONLINE:** Online kurulum sistemi

---

## URUN DETAYLARI

### DOME Urun Kodu
```
M21 DOME [BOYUT] [SET_TIP]
             │          │
             │          └─── SET PVC ONLINE, SET TUL ONLINE
             └─── Boyut (12F=12 foot)
```

---

## MALZEME YAPISI

### Ana Malzemeler
- **DEMIR:** Borulu şantiye
- **PASLANMAZ:** Paslanmaz bağlantı elemanları
- **PVC:** PVC örtü
- **TÜL:** Tül/neopren örtü

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Pylon Signs** - Pilon tabelalar
- **Shelter Systems** - Barınak/şemsiye sistemleri
- **Outdoor Structures** - Dış mekan yapıları

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M21) |
|---------|-------|------------|
| Pylon | Var | Var (92 urun) |
| Dome | Yok | Var (6 urun) |
| KNP | Yok | Var (5 urun) |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M21 DOME 12F | Shelter Dome 12ft Borulu | 159.97€ |
| M21 DOME 12F SET PVC ONLINE | Dome + PVC Set | 349.35€ |
| M21 DOME 12F SET TUL ONLINE | Dome + Tül Set | 289.49€ |

Tahmini satış fiyatı: Maliyet x 1.6-2.0 = **260-700€**

---

## M21 URUN AILESI OZETI

```
M21 PYLON VE ŞEMSİYE (106 urun)
├── PYLON - Dikilitaş (92)
│   └── Dis mekan goretim tabelalari
├── DOME - Şemsiye/Küresel (6)
│   └── 3V 5/9 kupsel barinak sistemleri
└── KNP - Kanopi (5)
    └── Dis mekan kanopi gollari
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
