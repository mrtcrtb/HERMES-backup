# ORES Display Fiyat Listesi — 12.04.2026

## Dosya
`/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/CLAUDE Price-list +BOYA 12.04.2026.xlsx`

## Genel Bakış
- **Toplam ürün:** 2,624
- **Unique family:** 45
- **3 sayfa:** price (sheet1) | family (sheet2) | boya (sheet3)

---

## Fiyat Yapısı — OresQuote JS Doğrulamalı

```
Malzeme Maliyet€ (K) → EXW TR (L = K×1.9734) → DISCOUNTED PRICE (M=L×1.10) → STANDARD (N=M×1.21)
```

**OresQuote kaskad parametreleri:** waste=4%, labor=15%, overhead=10%, profit=50%
**Çarpan:** (1.04)×(1.15)×(1.10)×(1.50) = **1.9734**

Örnek: M03 LLB S EL 25 021030
- Maliyet: 9.1 €
- EXW: 9.1 × 1.9734 = **18.20€** ✓
- M: =L×1.10 = 20.02
- N: =M×1.21 = 24.22

> ⚠️ "EXW = Maliyet × 2" yaklaşıktır ancak kesin çarpan 1.9734'tür.

---

## Fiyat Sayfası Sütun Yapısı (sheet1)

| Sütun | İçerik |
|-------|--------|
| A | Family kod (M01, M02...) |
| B | Family name |
| C | Master category |
| D | Product Code |
| E | Description |
| F | Poster Size (A4, A3, B2...) |
| G | BOYA FAKTÖR€ × Çevre |
| H | İç/dış Mekan |
| I | Işıklı / ışıksız |
| J | TT/CT (Tek/Çift Taraflı) |
| K | Malzeme Maliyet€ |
| L | EXW TR (= K×2) |
| M | DISCOUNTED PRICE (= L×1.1) |
| N | STANDARD (= M×1.1) |

---

## Boya Sayfası Sütun Yapısı (sheet3)

| Sütun | İçerik |
|-------|--------|
| A | Master category |
| B | BOYA FAKTÖR€ |
| C | Stock name |

---

## Boya Faktörleri — TAM LİSTE (sheet3'ten)

### M01 — Afiş Çerçeveleri

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M01 PF (Poster Fix Set) | 0.5 | |
| M01 PFAST (Poster Fast / Memo Rail) | 0.5 | |
| M01 PFBS (Basic Frame Magnetic Back) | 0.5 | |
| M01 PFRD 25 (Round corner, Double sided) | 1.25 | |
| M01 PFRD 32 | 1.35 | |
| M01 PFRS 25 (Round corner Poster Frame) | 0.6 | |
| M01 PFRS 32 | 0.75 | |
| M01 PFSS 20 | 0.5 | |
| M01 PFSS 20 FLAT | 0.55 | |
| M01 PFSS 25 | 0.6 | Standart |
| M01 PFSS 25 FLAT | 0.6 | |
| M01 PFSS 25 SECURITY | 0.6 | |
| M01 PFSS 28 | 0.65 | |
| M01 PFSS 30 | 0.6 | |
| M01 PFSS 32 | 0.7 | |
| M01 PFSS 32 FLAT | 0.7 | |
| M01 PFSS 32 LOCKED | 0.7 | |
| M01 PFSS 32 SECURITY | 0.7 | |
| M01 PFSS 35 | 0.7 | |
| M01 PFSS 38 | 0.75 | |
| M01 PFSS 40 | 0.75 | |
| M01 PFSS 45 SECURITY | 0.8 | |
| M01 PFSS 46 | 0.8 | |
| M01 PFSS 70 | 1.7 | |
| M01 PFSS 80 | 2.0 | |
| M01 PFSS DECORATIVE | 0.75 | |
| M01 PFSD 25 (Double Sided) | 1.25 | |
| M01 PFSD 46 | 1.5 | |

**Katalog Varyantları (ayrı ürün satırı olarak mevcut):**
- `R9005` → RAL 9005 Siyah (varsa ayrı satır)
- `R9016` → RAL 9016 Beyaz (varsa ayrı satır)
- `FT` → Çift taraflı bant
- `WP` → Waterproof
- `B1` → B1 koruma (cam)
- `PP` → Polistiren (PS arkalık)
- `S25` → Slim versiyon

### M02 — Kaldırım Panoları

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M02 SWSD 25 | 0.6 | |
| M02 SWSD 35 | 0.7 | |
| M02 SWSD 35 WP (Waterproof Eco) | 3.0 | Yüksek — dış mekan |
| M02 SWSD 46 | 0.8 | |
| M02 APSD 25E | 0.6 | |

### M03 — Işıklı Ürünler

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M03 LLB S EL 25 (Single LED) | 1.25 | |
| M03 LLB D EL 25 (Double LED) | 2.0 | |
| M03 LLFP (LED Flat Panel) | 1.5 | |
| M03 LLBS S 25 | 1.25 | |
| M03 LLBS D 25 | 2.0 | |
| M03 LLBS S 35 | 1.25 | |
| M03 LLBS D 35 | 2.0 | |

### M04 — Bilgilendirme Panoları

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M04 MBS 25 SB LED | 3.0 | |

### M05 — Poster Standlar

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M05 PSRS 32EY | 3.0 | |

### M09 — Tekstil Çerçeveler

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M09 FF 17 | 0.8 | |
| M09 FF 32 | 1.25 | |
| M09 FF 34 B | 1.5 | |
| M09 FF 34 S | 1.5 | |
| M09 FF 37 | 1.5 | |
| M09 FF 45 | 1.5 | |
| M09 FF 49 | 2.0 | |
| M09 FF 50 | 2.0 | |
| M09 FF 50K | 2.0 | |
| M09 FF 55 | 1.5 | |
| M09 FF 60 | 1.75 | |
| M09 FF 75 | 2.0 | |
| M09 FF 80 | 2.5 | |
| M09 FF 90 | 2.0 | |
| M09 FF 95 | 2.5 | |
| M09 FF 110 | 2.5 | |
| M09 FF 150 | 3.0 | |
| M09 FF 160 | 3.5 | |
| M09 FF 200 | 4.0 | |

### M10 — İlan Panoları

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M10 SC SLS H1 V1 (Magnetic Noticeboard) | 2.5 | |
| M10 SC MXS H4 V2 TC | 4.0 | |

### M13 — Teşhir&Vitrin Ürünleri

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M13 SC 5050200 | 3.0 | |
| M13 SCS 9550200 | 4.0 | |

### M20 — Akrilik Ürünler

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M20 AC LPT 01 (Acrylic Laptop Stand) | 0 | |
| M20 AC LPT 02 | 0 | |

### M21 — Outdoor Ürünler

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| M21 PYLON DF | 3.0 | |
| M21 PYLON DC | 3.0 | |

### S01 — Aluminyum Profil (3mt boy)

| Master Category | Boya Faktör€ | Not |
|-----------------|-------------|-----|
| S01 25 17S 3050 MEV1 (FF17 3m silver) | 0.8 | |
| S01 25 34B 3050 MEV1 (FF34 B 3m) | 2.0 | |
| S01 25 34S 3050 MEV1 (FF34 S 3m) | 2.0 | |
| S01 25 050 3050 MEV1 (FF50 3m) | 2.0 | |
| S01 25 80D 3050 MEV1 (FF80 3m) | 3.0 | |
| S01 25 110 3050 MEV1 (FF110 3m) | 3.0 | |
| S01 25 200 3050 MEV1 (FF200 3m) | 3.0 | |

---

## Özel RAL Renk Uygulaması

### Katalogta Olan RAL Varyantları

PFSS 25 serisinde katalogda doğrudan ürün satırı olarak mevcut:
- `R9005` — RAL 9005 Siyah (ayrı ürün kodu)
- `R9016` — RAL 9016 Beyaz (ayrı ürün kodu)

### Katalogta Olmayan Özel RAL

Katalogda RAL 5020, RAL 1026, RAL 5002 gibi renkler için ayrı ürün satırı **YOKTUR**.

**Tahmini boya farkı formula:**
```
Renk farkı = Çevre (mt) × boya_faktör × 1.5
```

Örnek: PFSS 25 500×700mm RAL 5020 için:
- Çevre = 2 × (500+700)/1000 = 2.4 mt
- Boya farkı = 2.4 × 0.6 × 1.5 = 2.16 € (tahmini)

> ⚠️ Bu tahmini bir değerdir. Gerçek boya maliyeti daha yüksek olabilir. Kullanıcı onaylamalı.

### Boya Farkı Renk Bazlı Çarpanlar

| Renk Grubu | Çarpan | Örnek |
|------------|--------|-------|
| Standart (eloksal/gümüş) | 1.0× | MEV1 |
| Beyaz/RAL 9016 | 1.0-1.2× | W |
| Siyah/RAL 9005 | 1.0-1.2× | BK |
| Ral standart | 1.0-1.3× | RAL xxxx |
| Özel/metallik renkler | 1.5-2.0× | R5020, R1026 |

---

## Örnek Ürün Fiyatları

### M01 — PFSS 25 Serisi (B2 Boyutu 500×700mm)

| Kod | Açıklama | Maliyet€ | EXW | STD |
|-----|---------|---------|-----|-----|
| M01 PFSS 25 050070 | Standart | 5.40 | 7.57 | 9.89€ |
| M01 PFSS 25 050070 R9005 | +RAL 9005 Siyah | 5.95 | 8.17 | 9.89€ |
| M01 PFSS 25 050070 WP | +Waterproof | 6.10 | 10.54 | 12.75€ |
| M01 PFSS 25 050070 FT | +Çift Taraflı Bant | 5.56 | 9.00 | 10.89€ |
| M01 PFSS 25 050070 B1 | +B1 Koruma (cam) | 7.20 | 13.07 | 15.81€ |
| M01 PFSS G25 050070 | +Galvaniz Arkalık | 6.36 | 11.70 | 14.16€ |
| M01 PFSS W25 050070 | +Beyaz (RAL 9016) | 6.95 | 13.10 | 15.85€ |

### M03 — Işıklı Ürünler

| Kod | Açıklama | Maliyet€ | EXW | STD |
|-----|---------|---------|-----|-----|
| M03 LLB S EL 25 021030 | Single LED Slim 25mm A4 | 9.10 | 18.20 | 22.96€ |
| M03 LLB S EL 25 030042 | Single LED Slim 25mm A3 | 11.97 | 23.93 | 28.96€ |
| M03 LLB S EL 25 042060 | Single LED Slim 25mm A2 | 19.80 | 39.60 | 47.92€ |
| M03 LLB D EL 25 021030 | Double LED Slim 25mm A4 | 14.24 | 28.48 | 34.46€ |
| M03 LLB D EL 25 060084 | Double LED Slim 25mm A1 | 52.83 | 105.66 | 127.85€ |

### M26 — Demir-Ahsap Ürünler

| Kod | Açıklama | Maliyet€ | EXW | STD |
|-----|---------|---------|-----|-----|
| M26 PRJ 04348 | Kontrplak Slot Stand 700×350×1800 | 54.70 | 109.41 | 132.39€ |
| M26 PRJ 04349 | Kontrplak Stand Eğri 500×450×1800 | 68.38 | 136.75 | 165.47€ |
| M26 PRJ 03764 | Portatif Masa 1150×700×760 Profil | 36.50 | 73.00 | 88.33€ |

---

## xlsx Okuma (Python — openpyxl yoksa)

```python
import zipfile, xml.etree.ElementTree as ET

def read_fiyat_listesi(path):
    with zipfile.ZipFile(path) as z:
        ss_xml = z.read('xl/sharedStrings.xml').decode('utf-8')
        ss_root = ET.fromstring(ss_xml)
        ns = {'x': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
        strings = []
        for si in ss_root.findall('x:si', ns):
            text = ''.join(t.text or '' for t in si.findall('.//x:t', ns))
            strings.append(text)
        # Sheet1 = fiyat, Sheet3 = boya
        sheet_xml = z.read('xl/worksheets/sheet1.xml').decode('utf-8')
        boya_xml = z.read('xl/worksheets/sheet3.xml').decode('utf-8')
        return strings, ET.fromstring(sheet_xml), ET.fromstring(boya_xml), ns

def find_product(strings, sheet_root, ns, keyword):
    """Ürün ara — keyword ürün kodunda veya ebatta geçerse döner"""
    for row in sheet_root.findall('.//x:row', ns):
        cells = row.findall('x:c', ns)
        row_data = []
        for c in cells:
            t = c.get('t', '')
            v_el = c.find('x:v', ns)
            v = v_el.text if v_el is not None else ''
            row_data.append(strings[int(v)] if t == 's' and v else v)
        if len(row_data) > 5:
            code = row_data[3]  # Product Code
            size = row_data[5]  # Poster Size
            if keyword.upper() in code.upper() or keyword.upper() in size.upper():
                yield row_data
```

---

## MASTER_Resimli.xlsx

Tek sayfa — Master category ile ürün görsellerini eşleştirir.
Görseller: `https://oresdisplay.com/wp-content/uploads/` altında barındırılır.
Ürün görseli gerektiğinde bu dosyadan URL çekilebilir.