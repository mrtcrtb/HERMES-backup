# OresQuote Fiyat Motoru — Keşif Notları

## Bulgu: OresQuote Excel'den Okuyor, BOM Hesaplamıyor

OresQuote sitesi (`oresdisplay.com`) dinamik BOM hesabı **yapmıyor**. 
Ürün fiyatları önceden hesaplanmış Excel fiyat listesinden okunuyor.

Sitedeki fiyat motoru JS dosyası: `pricing-framebot-k5dll6rT.js`

---

## Po() Fonksiyonu — Kaskad Formülleri

```javascript
var O = S * (wasteRate / 100);        // Fire
var z = S + O;                        // Fire sonrası ham
var D = S * (laborCost / 100);        // İşçilik (HAM üzerinden)
var H = z + D;                        // Fire + işçilik
var I = S * (overhead / 100);         // G.Gider (HAM üzerinden)
var V = H + I;                        // Birim maliyet
var J = V * (1 + profitMargin/100);   // EXW satış fiyatı
```

**Default parametreleri:**
```javascript
wasteRate   = 4    // %
laborCost    = 15  // %
overhead     = 10  // %
profitMargin = 50  // %
```

**Kaskad çarpanı:** (1.04)×(1.15)×(1.10)×(1.50) = **1.9734**

---

## Site Fiyat Göstergesi — 3 Panel

OresQuote sitesinde ürün detay sayfasında 3 fiyat gösteriliyor:
1. **Malzeme Maliyet€** — ham malzeme (EXW listesinden)
2. **EXW** — kaskad uygulanmış (Malzeme × 1.9734)
3. **Discounted/List** — EXW × 1.10 → × 1.21 (sırasıyla)

---

## katalog_hesapla.py vs OresQuote Karşılaştırması

| Parametre | katalog_hesapla.py | OresQuote JS | Fark |
|-----------|-------------------|--------------|------|
| Fire | 3-5% (ayar) | **4%** | OQ sabit |
| İşçilik | 15% | 15% | Aynı |
| G.Gider | 8-10% (ayar) | **10%** | OQ daha yüksek |
| Kar | 25-50% (ayar) | **50%** | OQ çok daha yüksek |
| **Toplam çarpan** | ~1.5991 | **1.9734** | OQ **1.23×** daha yüksek |

**Sonuç:** Aynı ham malzeme maliyeti için OresQuote ≈ katalog_hesapla × 1.23 fiyat veriyor.

---

## Fiyat Listesi Dosyaları

| Dosya | İçerik |
|-------|--------|
| `0OresDisplay_Price_Katalog_2468_FINAL.xlsx` | Fiyat listesi (aynen kullanılıyor) |
| `MASTER_Resimli.xlsx` | Ürün görselleri URL |

**0OresDisplay_Price_Katalog_2468_FINAL.xlsx sütunları:**
```
A: Product Code
B: Master Category  
C: Family Code
D: Family Name
E: Description
F: Poster Size
G: Perimeter (m)
H: Area (m²)
I: Boya Faktörü (€/m)
J: Pre-Painted
K: Mekan
L: Işık
M: Taraf
N: Malzeme Maliyet€
O: EXW TR (€)
P: Discounted (€)
Q: Standard / Liste (€)
R: Images
```

> Not: Bu dosya 0OresDisplay_Price_Katalog_2468_FINAL.xlsx olarak mühürlü — fiyat listesi geçici değil, son hali.