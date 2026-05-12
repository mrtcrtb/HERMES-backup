# M99 - Özel Gıda ve Perakende Teşhir Sistemleri Detaylı Analiz

**Ürün Grubu:** Gıda Sektörü Teşhir Sistemleri, Mağaza Mobilyaları ve Özel Teşhir
**BOM Kayıtlı Ürün:** 363 ürün
**İlgili Dosyalar:** ores-memory.md, teknik-malzeme-rehberi.md

---

## M99 ÜRÜN YAPISI

### Ana Tipler

| Tip | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PRJ | Project (Özel) | 158 |
| PIZZA | Pizza Teşhir | 75 |
| EDEN | Eden (Gıda Market) | 23 |
| OPR | Opro (Operatör) | 18 |
| BAKERY | Fırın/Nakliye | 8 |
| HARF | Harf (Kesen) | 6 |
| BP | Banth Panel | 4 |
| MU | Mudi (Özel) | 4 |

### Ürün Kodlama Sistemi

```
M99 [TIP] [SERI] [BOYUT] [YÜZEY]
 │     │     │        │        │
 │     │     │        │        └─── Yuzey islemi
 │     │     │        └─── Ebat
 │     │     └─── Seri numarası
 │     └─── Urun tipi
 └─── Ana grup
```

---

## ÖNEK ÇIKAN ÜRÜNLER

### CHERY Stand - Coffee/Tea Counter
```
M99 203-COFFE TEA COUNTER
CHERY Stand 203-Coffe Tea Counter 1100X3040MM /F12
Maliyet: 578.91€

M99 203-WHITE UNITS
CHERY Stand 203-Coffe Tea Counter White Units /Glo
Maliyet: 302.79€

M99 204-2.3A UPRIGHT
CHERY Stand 204 2.3A Upright Coffee Tea Back Bar 3
Maliyet: 73.91€
```

### Pizza Teşhir
```
M99 PIZZA [SERI]
Pizza teşhir ve servis ekipmanları
```

### Eden - Gıda Market Sistemi
```
M99 EDEN [SERI]
Gıda market teşhir sistemi
```

---

## SEKTÖREL ÇÖZÜMLER

### 1. Gıda Sektörü (CHERY, PIZZA, EDEN)

**CHERY Stand Sistemi:**
- Cafe/coffee shop teşhirleri
- Tea counter (çay/kahve tezgahları)
- Back bar sistemleri
- Mobil üniteler

**Eden Gıda Market:**
- Süpermarket reyon sistemleri
- Soğuk hava deposu rafları
- Taze gıda teşhirleri

**Pizza Teşhir:**
- Pizza servis teşhirleri
- Sıcak tutucular
- Tezgah sistemleri

### 2. Perakende (OPR, BP, HARF)

**OPR - Operatör Rafları:**
- Mağaza içi raf sistemleri
- Aksesuar standları

**HARF - Kesen Harf:**
- Özel kesimli harf panelleri
- Dekoratif yüzeyler

**BP - Banth Panel:**
- Banth (bandaj) panelleri
- Özel teşhir yüzeyleri

---

## MALZEME YAPISI

### Ana Malzemeler
- **AHŞAP:** Masif ahşap (kayın, huş, ceviz)
- **MDF:** Orta yoğunluklu sunta
- **MDFLAM:** Lake kaplı MDF
- **ALU:** Alüminyum profiller
- **PASLANMAZ:** Paslanmaz çelik (gıda için)
- **TEMPER:** Temperli cam

### Yuzey Islemleri
- **BEYAZ:** Lake beyaz
- **RENKLİ:** UV/RAL boya
- **AHŞAP:** Doğal ahşap kaplama
- **İNOX:** Paslanmaz çelik görünümü

---

## SAMET KARŞILAŞTIRMASI

SAMET'te benzer urunler:
- **Cherry System** - Cafe teşhir sistemleri
- **Bakery Displays** - Fırın teşhirleri
- **Food Retail** - Gıda perakende sistemleri
- **Custom Projects** - Özel proje ürünleri

### Teknik Karşılaştırma

| Ozellik | SAMET | ORES (M99) |
|---------|-------|------------|
| Cafe/coffee | Var | Var (CHERY) |
| Pizza teşhir | Var | Var |
| Eden/gida | Yok | Var |
| Ozel proje | Var | Var |

---

## FIYAT-MALIYET ANALIZI

| Urun Kodu | Urun Adi | Maliyet |
|-----------|----------|---------|
| M99 203-COFFE TEA COUNTER | CHERY Coffee Tea Counter | 578.91€ |
| M99 203-WHITE UNITS | CHERY White Units | 302.79€ |
| M99 204-2.3A UPRIGHT | CHERY Upright | 73.91€ |

Tahmini satış fiyatı: Maliyet x 1.5-2.0 = **450-1200€**

---

## M99 URUN AILESI OZETI

```
M99 GIDA VE PERAKENDE TEŞHIR (363 urun)
├── CHERY - Cafe/Coffee Tea Sistemleri (205)
│   ├── Coffee Counter
│   ├── Tea Bar
│   ├── Back Bar
│   └── White Units
├── PIZZA - Pizza Teşhir (75)
│   └── Pizza servis teşhirleri
├── EDEN - Gida Market Sistemleri (23)
│   └── Süpermarket reyon sistemleri
├── OPR - Operatör Raflari (18)
│   └── Mağaza aksesuar rafları
├── BAKERY - Firin/Nakliye (8)
│   └── Fırın ekipmanları
├── HARF - Kesen Harf (6)
│   └── Özel kesimli paneller
└── BP - Banth Panel (4)
    └── Banth sistemleri
```

---

**Son Güncelleme:** Mayıs 2026
**Kaynak:** BOM Excel Sheet3
