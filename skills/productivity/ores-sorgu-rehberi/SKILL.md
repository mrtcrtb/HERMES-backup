---
name: ores-sorgu-rehberi
description: ORES ürün/satış verileri üzerinde çalıştırılabilecek tüm sorguların listesi — karşılaştırma türleri, Excel yolları, örnek sorgular ve uygulama adımları.
---

# ORES Sorgu Rehberi

## Veri Kaynakları

| Dosya | Yol | Sheet | İçerik |
|---|---|---|---|
| Katalog | `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx` | 1 | 2,468 ürün — EXW, Discounted, Standard fiyatları |
| Fatura | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/2022-2026 Ürün Fatura listesi.xlsx` | 1 | 40,049 fatura satırı (tarih, müşteri, miktar, birim€) |
| Fatura min-max | aynı | 2 | 8,190 ürünün min/max birim fiyatı |
| BOM | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx` | 3 | 16,637 ürünün toplam maliyeti |
| Kod Sözlüğü | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/OresQuote_Sozluk.xlsx` | — | 119 kod kısaltması |
| Kod Sözlüğü .md | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/OresQuote_Sozluk.md` | — | Referans dosyası |
| **Paylaşılan Bilgi** | `C:\Users\mrtcr\Documents\HERMES\hermes-memory\` | — | CLI + Desktop ortak memory & soul dosyaları |

---

## Sorgu Kategorileri

### 1. Fatura Fiyatı vs Katalog Fiyatı

**Min-EXW karşılaştırması** — Her ürün için fatura minimum birim fiyatı vs katalog EXW fiyatı.

**Max-Standard karşılaştırması** — Her ürün için fatura maximum birim fiyatı vs katalog Standard fiyatı.

**Uçurum tespiti**: >%10 fark veya >5€ mutlak fark → turuncu/sarı hücre.

```
Adımlar:
1. read_xlsx(Fatura)[2] → min-max sheet
2. read_xlsx(Katalog)[1] → ProductCode/EXW/Standard
3. Eşleştir, fark ve % hesapla
4. write_xlsx(out, headers, results, orange_rows, yellow_rows)
```

**Örnek çıktı dosyası**: `/mnt/c/Users/mrtcr/Documents/HERMES/ores/Fatura_Karsilastirma_Katalog.xlsx`

---

### 2. BOM Maliyeti vs Katalog Fiyatı

Her ürünün fire sonrası üretim maliyeti (BOM Sheet3) vs katalog EXW/Discounted/Standard.

```
Adımlar:
1. read_xlsx(BOM)[3] → Ürün Kodu, Toplam Maliyet
2. read_xlsx(Katalog)[1] → ProductCode, EXW, Disc, Std
3. En yakın standart ebat eşleştirmesi (varsa)
4. Karşılaştırma tablosu + write_xlsx
```

**Otomatik ebat eşleştirme** (A-Pano için):
- B2=500×700, A1=594×841, B1=700×1000, A0=841×1189, B0=1000×1400

**Otomatik ebat eşleştirme** (Framebot/LLBS için):
- A5=148×210, A4=210×297, A3=297×420, A2=420×594, A1=594×841, A0=841×1189
- B3=350×500, B2=500×700, B1=700×1000, B0=1000×1400

---

### 3. Standart Kodlu Ürün Sorgulaması

Ürün kodu verildiğinde tüm karşılaştırmaları tek tabloda sun:
1. BOM maliyeti
2. En yakın standart ebat katalog fiyatı (EXW/Disc/Std)
3. Bot hesabı (varsa)
4. Fatura fiyat aralığı (min-max)

```
Tabloda gösterilecek sütunlar:
Ürün Kodu | BOM Maliyet€ | EXW€ | Discounted€ | Standard€ | Min Fatura€ | Max Fatura€ | Fark Min-EXW | Fark Max-Std | %Fark
```

---

### 4. Müşteri Bazlı Satış Analizi

Belirli bir ürünün hangi müşterilere, ne zaman, ne fiyatla satıldığı.

```
read_xlsx(Fatura)[1] → Ürün Kodu/Müşteri/Tarih/Birim€/Toplam€
```

---

### 5. Motor Karşılaştırması

Beş OresQuote motorunun aynı ürün için hesapladığı fiyatları karşılaştırır.
- tekstilbot, framebot, llbs, magnet, apano
- Formül farklılıkları: hamMaliyet vs rawTotal

---

### 6. Yıllık Fiyat Trendleri

Aynı ürünün farklı yıllardaki fatura fiyatlarını karşılaştırır.
Bunu yapmak için fatura Sheet1'de tarih gruplama gerekir.

---

### 7. Min-Max Fiyat Uçurum Analizi

Fatura Sheet2'deki min-max farkı büyük olan ürünleri bulur.
Bu ürünler farklı müşterilere çok farklı fiyatlardan satılmış.

---

## Turuncu/Sarı Renk Eşikleri

| Karşılaştırma | Turuncu (MIN-EXW) | Sarı (MAX-STD) |
|---|---|---|
| % fark | >%10 | >%10 |
| Mutlak fark | >5€ | >5€ |

Turuncu = Min Fatura, EXW'den çok farklı
Sarı = Max Fatura, Standard'dan çok farklı

---

## Bot Motor Detayları (memory'den)

- 5 motor: tekstilbot.ts(4varyant), framebot.ts, llbs.ts, magnet.ts, apano.ts
- Kaskad taban: tekstilbot/magnet/apano = hamMaliyet (fire sonrası toplam), framebot/llbs = rawTotal
- Çarpan: katalog×1.5991 (f%3/GG%8/K%25), OQ×1.9734 (f%4-5/GG%10/K%50)
- Kaynak: `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/`

---

## Hedef: Karşılaştırma Zinciri

Her standart kodlu ürün sorgulamasında şu tablo gösterilmeli:

```
Ürün: M02 SWSD 35 070100 WP
─────────────────────────────────────────────
BOM Maliyet        : €XX.XX
Katalog EXW         : €XX.XX
Katalog Discounted  : €XX.XX
Katalog Standard    : €XX.XX
Fatura Min          : €XX.XX  (fark: +X.X%)
Fatura Max          : €XX.XX  (fark: +X.X%)
─────────────────────────────────────────────
Uçurum varsa → Excel'e turuncu olarak yazılır
```