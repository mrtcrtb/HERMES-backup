# SAMET Rakip Analiz Referansı

SAMET (samet.com.tr) rakiplerinin 619 ürünlük WooCommerce CSV kataloğu.

## Dosya Yolu
```
/mnt/c/Users/mrtcr/Documents/HERMES/ores/SAMET prdocuts-en.csv
```

## CSV Yapısı
- Toplam: 619 ürün
- Sütunlar: ID, Type, SKU, Name, Short description, Description, Regular price, Sale price, Categories, Tags, Length/Width/Height (cm), Weight (kg), Images, vb.

## Kategori Dağılımı (Ürün Sayısı)

| Kategori | Sayı |
|----------|------|
| Spare Parts and Accessories | 125 |
| Exhibition Solutions | 71 |
| Poster Frames | 45 |
| Furniture Collections | 35 |
| Outdoor Sidewalk Signs | 25 |
| Light Boxes & illuminated Displays | 25 |
| Protective Hygiene Barriers | 22 |
| Brochure Stands | 21 |
| Textile Frames | 21 |
| Notice Boards | 21 |
| Poster Stands | 17 |
| Shopfitting Displays | 17 |
| Counters | 15 |
| Sidewalk Signs | 13 |
| Acrylic Products | 13 |
| Infoboards | 12 |
| Dynamic Stands | 10 |
| Chalk Board Frames | 10 |
| Door Signs & Directories | 10 |
| Outdoor Notice Boards | 8 |
| Barriers and Stanchions | 7 |
| Chrome Line | 4 |
| Outdoor Signs | 4 |

## ORES Karşılıkları

### M01 Snap Frame → SAMET Poster Frames
| SAMET | ORES |
|-------|------|
| Snap Frame - 20/25/28/30/32/35/40 mm | PFSS xx |
| Safety Snap Frame - 25/45 mm | PFSS Sxx |
| Wooden Look Snap Frame | PFSS Wxx |
| Slide in Frame | SIF |
| Stretch Frame | SF |

### M02 A-Pano → SAMET Sidewalk Signs
| SAMET | ORES |
|-------|------|
| Poster Swing "Water Base" | SWRD |
| Poster Swing "Metal Base" | SWSD |
| A Board "Weather Resistant" | SWSD WP |
| Basic Steel A Board Magnetic | SAPB |

### M03 LED Lightbox → SAMET Light Boxes
| SAMET | ORES |
|-------|------|
| Classic Light Box Round/Mitred | CLD |
| Slim Light Box | LLBS |
| Delta Light Box LED | LED |
| Led Frame 25/30/35/46 mm | CLD/LED |
| Totem "Semi"/"Ganz" | ESLD |
| Crystal LED Frame | CLD Crystal |
| Magnet LED Frame | LED Magnet |
| Chrome Lightbox Stand | LED Chrome |

### Teknik Karşılaştırma

| Özellik | SAMET | ORES |
|---------|-------|------|
| Profil | 18-46mm, E6/EV1 eloksal | 20-60mm |
| LED | Edge-lit, Backlit | Edge-lit, Backlit |
| Montaj | Duvar, askı, ayak, totem | Duvar, askı, ayak, totem |
| Kullanım | İç mekan odaklı | İç/dış mekan |

## Fiyat Karşılaştırma

SAMET fiyatları CSV'de "Regular price" sütununda. CSV'de fiyat çoğu ürün için boş (bayi sistemi muhtemelen).

ORES fiyatları: BOM × çarpan
- Katalog: ×1.5991
- OQ Satış: ×1.9734

## Rakip Analiz Komutu

```python
import csv

csv_path = '/mnt/c/Users/mrtcr/Documents/HERMES/ores/SAMET prdocuts-en.csv'
with open(csv_path, 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    samet = list(reader)

# Kategoriye göre filtrele
category = 'Light Boxes & illuminated Displays'
products = [r for r in samet if category in r.get('Categories', '')]

for p in products:
    print(f"{p['Name']}: {p.get('Regular price', 'N/A')}")
```

## SAMET Güçlü Yönleri

1. **Crystal LED serisi** — glass-look acrylic yapı
2. **Chrome görünümlü** — krom kaplama estetik
3. **Premium tasarım** — özellikle mobilya serisi
4. **Uluslararası marka** — EMEA satış ağı

## ORES Fırsatları

1. SAMET Crystal → ORES CLD Crystal versiyonu
2. SAMET Chrome → ORES krom görünümlü seçenek
3. Premium segment → tasarım iyileştirmesi

## Not

SAMET CSV'sinde fiyatlar genellikle boş (bayi/yetkili satıcı sistemi). Fiyat karşılaştırması için fatura Excel veya web siteleri kullanılmalı.
