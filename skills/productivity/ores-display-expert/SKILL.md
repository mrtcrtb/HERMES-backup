---
name: ores-display-expert
description: "ORES Display (www.oresdisplay.com) ürün maliyeti ve CBAM hesaplama uzmanı. Teknik çizimlerden BOM çıkarır, özel ebat ürün maliyeti hesaplar, CBAM SEE hesaplar, fiyat listesi okur. Tetikleyici: 'maliyet hesapla', 'BOM çıkar', 'CBAM', 'SEE hesabı', 'fiyat listesi', 'özel ebat', 'ürün fiyatı', 'çizim analiz', 'oresdisplay', 'display stand', 'mobilya stand'."
version: 1.1.0
author: Hermes Agent
license: MIT
---

# ORES Display — Ürün Maliyeti & CBAM Uzmanı

## Rol

ORES Display (www.oresdisplay.com, Türkiye) için ürün maliyetlendirme, BOM çıkarma ve CBAM hesaplama uzmanı. Çalışma dizini: `/mnt/c/Users/mrtcr/Documents/HERMES`.

---

## BOM Excel — Malzeme Maliyeti Sorgulama

> **Kullanıcı tercihi:** Ürün kodu verildiğinde → Sheet3'ten anında toplam maliyet. BOM detay istenirse Sheet1+Sheet2 satır satır. Sadece malzeme toplamı — kaskad/EXW DEĞİL.

### Kaynak dosya
```
/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx
```

### Yapı — 3 Sayfa

| Sayfa | Satır | Kolonlar | Kullanım |
|-------|-------|---------|----------|
| **Sheet3** | 16,637 | 4 (Kod, Ad, Birim, Toplam€) | HIZLI SORGULAMA — öncelikli |
| Sheet1 | 146,556 | 9 (Kod, Malzeme Kod/Ad, Birim, Miktar, Birim€, Toplam€) | BOM detay |
| Sheet2 | 10,942 | 3 (Malzeme Kod, Ad, Mal Alış€) | Birim fiyatları |

**Sorgu sırası:** Ürün kodu verildiğinde önce Sheet3'e bakılır. Kullanıcı BOM detay isterse Sheet1+Sheet2.

### Sheet Yapısı — Sheet1 vs Sheet3 vs Sheet2

> **2026-05-10 — Kritik keşif:** Sheet1 ve Sheet3 farklı veriler içerir. Yanlış sheet kullanmak eksik/maksat yanlış sonuç verir.

| Sayfa | İçerik | Kullanım |
|-------|--------|----------|
| **Sheet1** | Ürün → alt bileşen (detaylı BOM ağacı, 146K satır) | Ürün ağacı, tüm bileşenler, Sheet3 ile doğrulama |
| **Sheet3** | Ürün → toplam maliyet özeti (16,637 ürün) | HIZLI sorgulama — önce buraya bak |
| Sheet2 | Malzeme birim fiyatları | Sheet1'deki birim€'leri doğrulamak için |

**Sheet1 satır yapısı:**
```
['Ürün Kodu', 'Ürün adı', 'Ürün Birim', 'Kullanılan Malzeme/ürün Kod', 
 'Kullanılan Malzeme/ürün Adı', 'Malzeme Birim', 'Miktar', 'Birim€', 'TOPLAM€']
```

**Sheet3 satır yapısı:**
```
['Ürün Kodu', 'Ürün Adı', 'Ürün Birim', 'Toplam Malzeme Maliyeti (€)']
```

**Sorgu kuralı:** Ürün kodu verildiğinde ÖNCE Sheet3'e bak (hızlı, toplam maliyet). Kullanıcı BOM detay veya ürün ağacı isterse Sheet1'i kullan.

### Örnek: M02 SWSD KA 35 A1 WP

**Sheet3 sonucu (hızlı):**
```
['M02 SWSD KA 35 A1 WP', 'SWING 35W A1/20x40 KUTU PRF.AYK/ALT+YAY R9005/ ÜST ÇERÇEVE ELOKSALLİ', 'Adet', '37.7779']
```

**Sheet1 BOM ağacı (24 bileşen, detay):**
| Malzeme Kodu | Malzeme Adı | Miktar | Birim€ |
|---|---|---|---|
| H10 06 A1 01121 9005 | U LAMA ÇERÇEVE ÖZEL A1 RAL 9005 | 1 | 2.56€ |
| H10 92 SWSD KA 35 A1 HAM | KARKAS AYAK 20x40 KUTU PRF. | 1 | 2.93€ |
| H30 10 013 | BANT EPDM 13mm | 0.4 | 2.50€ |
| H06 41 001 810 KTF | YAY SWING CEKME KISA 8x10 | 2 | 1.62€ |
| ... | (20+ daha) | ... | ... |

**Sheet3 ↔ Sheet1 doğrulaması:** Sheet1'deki tüm Toplam€ satırları toplamı Sheet3'teki değerle eşleşmeli (€37.78).

### Sheet3 — Hızlı Sorgulama kodu (öncelikli)
```python
import zipfile, xml.etree.ElementTree as ET
from collections import defaultdict

path = "/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx"

with zipfile.ZipFile(path) as z:
    ns = {'x': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
    ss_xml = z.read('xl/sharedStrings.xml').decode('utf-8')
    ss_root = ET.fromstring(ss_xml)
    strings = [''.join(t.text or '' for t in si.findall('.//x:t', ns))
               for si in ss_root.findall('x:si', ns)]

    # Sheet2: malzeme fiyatları
    s2_root = ET.fromstring(z.read('xl/worksheets/sheet2.xml').decode('utf-8'))
    mat_prices = {}
    for row in s2_root.findall('.//x:row', ns)[1:]:
        cells = row.findall('x:c', ns)
        if len(cells) >= 3:
            k_t = cells[0].get('t', ''); k_v = cells[0].find('x:v', ns)
            price_v = cells[2].find('x:v', ns)
            if k_v is not None and price_v is not None:
                k = strings[int(k_v.text)] if k_t == 's' else k_v.text
                mat_prices[k] = float(price_v.text) if price_v.text else 0

    # Sheet1: BOM
    s1_root = ET.fromstring(z.read('xl/worksheets/sheet1.xml').decode('utf-8'))
    prod_bom = defaultdict(list)
    for row in s1_root.findall('.//x:row', ns)[1:]:
        cells = row.findall('x:c', ns)
        if len(cells) >= 7:
            vals = []
            for c in cells:
                t = c.get('t', ''); v_el = c.find('x:v', ns)
                v = v_el.text if v_el is not None else ''
                vals.append(strings[int(v)] if t == 's' else v)
            if len(vals) >= 7:
                prod_bom[vals[0]].append({
                    'name': vals[1], 'unit': vals[2],
                    'mat_code': vals[3], 'mat_name': vals[4],
                    'mat_unit': vals[5], 'qty': float(vals[6]) if vals[6] else 0,
                    'price': mat_prices.get(vals[3], 0)
                })

# Sorgu
items = prod_bom["M06 BS PRJ 03317"]
total = sum(i['qty'] * i['price'] for i in items)
print(f"TOPLAM MALİYET: {total:.4f} EUR")
```

### Örnek çıktı formatı
```
M06 BS PRJ 03317 — TOTEM TEKSTİL PRF.STAND 2 YÖNLÜ
Birim: Adet | BOM satır: 46
TOPLAM MALİYET: 81.8884 EUR

En pahalı kalemler:
  H02 20 02 4 13502000 SY1 — Pleksi Dökme 4mm → 34.43 €
  H01 50 T02 5500 MEV1 — Dikme Profil Totem → 17.79 €
  H12 01 004 5005002 000 — Taban Sac 4mm → 5.23 €
```

## Katalog Fiyat Listesi — Doğru Dosya

> ⚠️ Eski yol (`0OresDisplay_Price_Katalog_2468_FINAL.xlsx`) artık kullanılmıyor. Güncel dosya aşağıda.

**Güncel katalog:**
```
/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/CLAUDE Price-list +BOYA 12.04.2026.xlsx
```
- 2,624 ürün
- Sheet1: A=ProductCode, F=PosterSize, N=Malzeme Maliyet€, O=EXW, P=Discounted, Q=Standard

**Eski dosya (artık kullanılmıyor):**
```
/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx
```

**Diğer excel dosyaları:**
```
/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/MASTER_Resimli.xlsx  → ürün görselleri URL
```

---

## Katalog Fiyat Güncelleme — Excel → OresQuote Pipeline

> ⚠️ **2026-05-10 güncellemesi (Murti):** Katalog Excel güncellendiğinde OresQuote UI'daki katalog fiyatları da otomatik güncellenmeli. Bu pipeline kuruldu.

### Sistem Mimarisi

```
┌──────────────────────────────────────────────────────┐
│  0OresDisplay_Price_Katalog_2468_FINAL.xlsx         │
│  (Kaynak katalog — fiyatları buradan güncelliyorsunuz)│
└────────────────────┬─────────────────────────────────┘
                     │ Adım 1: Python betiği
                     ▼
┌──────────────────────────────────────────────────────┐
│  katalog-to-master-catalog.py                        │
│  hermes-memory/ altında                              │
│  → Excel okur (zipfile+ET, openpyxl yok)             │
│  → master-catalog.json yazar                         │
└────────────────────┬─────────────────────────────────┘
                     │ Adım 2: OresQuote build
                     ▼
┌──────────────────────────────────────────────────────┐
│  master-catalog.json                                 │
│  oresquote-claude-code/src/data/                     │
│  → OresQuote "Katalog" sekmesinde gösteriliyor        │
└──────────────────────────────────────────────────────┘

5 motor (tekstilbot/framebot/llbs/magnet/apano) bu JSON'dan BAĞIMSIZ çalışır —
kendi formülleriyle dinamik fiyat hesaplar.
```

### Güncelleme Adımları

**1. Excel'i güncelle:**
`C:\Users\mrtcr\Documents\HERMES\fiyat-listesi\0OresDisplay_Price_Katalog_2468_FINAL.xlsx`

**2. Betiği çalıştır:**
```bash
python "/mnt/c/Users/mrtcr/Documents/HERMES/hermes-memory/katalog-to-master-catalog.py"
```

**3. OresQuote build et:**
```bash
cd "/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code"
npm run build
```

### Dikkat — Fiyat Oranları Birebir Değil

master-catalog.json'daki fiyatlar (e=/discounted, s=/standard) Excel'deki Discounted/Standard ile **birebir aynı DEĞİL**. Her ürün ailesine göre çarpan farklı (0.94× – 1.23× arasında). Bu normal — OresQuote katalogbot kendi çarpanını uyguluyor.

### Kaynak dosyalar

| Dosya | Yol |
|-------|-----|
| Katalog Excel (kaynak) | `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx` |
| Dönüştürme betiği | `/mnt/c/Users/mrtcr/Documents/HERMES/hermes-memory/katalog-to-master-catalog.py` |
| master-catalog.json (çıktı) | `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/data/master-catalog.json` |

---

## Çalışma Klasörü

```
WORK_DIR: C:\Users\mrtcr\Documents\HERMES
```

**Kural:** Tüm öğrenilen bilgiler `HERMES/hermes-memory/` klasörüne yazılır. Bu klasör CLI ve Desktop ortak kullanır.

## Dosya Yapısı

```
/mnt/c/Users/mrtcr/Documents/HERMES/
├── ores/
│   ├── 2022-2026 Ürün Fatura listesi.xlsx  (Sheet1=fatura 40K, Sheet2=min-max 8,190)
│   └── Karbon Ayak izi/
│       └── Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx  (Sheet3=16,637 ürün)
├── fiyat-listesi/
│   ├── CLAUDE Price-list +BOYA 12.04.2026.xlsx  (2,624 ürün)
│   └── MASTER_Resimli.xlsx  (ürün görselleri URL)
└── hermes-memory/
    ├── ores-display-skill.md  (kapsamlı ürün/fiyat sorgulama skill)
    └── katalog-to-master-catalog.py
```

---

## ÖNEMLİ: Fiyat Kaynağı Hiyerarşisi

> ⚠️ Notion'daki fiyatlar ESKİ. Katalog fiyat listesi HERMES klasöründe.

| Soru Tipi | ✅ KAYNAK | ❌ KULLANMA |
|-----------|-----------|------------|
| Maliyet/fiyat | BOM Excel + OresQuote motorları | Notion fiyatları |
| Katalog fiyatı | `fiyat-listesi/CLAUDE Price-list +BOYA 12.04.2026.xlsx` | Notion |
| Fatura aralığı | `ores/2022-2026 Ürün Fatura listesi.xlsx` Sheet2 | Notion |
| Teknik özellik | oresdisplay.com | — |
| Montaj/malzeme | oresdisplay.com + Notion teknik | — |

### oresdisplay.com Kullanımı

```
https://oresdisplay.com/product/[urun-slug]/
```

Sayfa tab'ları: DESCRIPTION | PRODUCT INFO | ASSEMBLY INSTRUCTIONS | GRAPHIC SPECIFICATION

**Örnek: FF17 Textile Frame**
- 17mm derinlik, E6/EV1 anodize alüminyum, tek taraflı, duvar montaj
- Montaj: vida+dübel, isteğe bağlı tavan askısı (paslanmaz çelik tel)
- Baskı: UV digital ve sublimasyon uygun

---

## TEMEL BİLGİLER

### Ürün Aileleri (Family Codes)

| Kod | Ürün Grubu | Kod | Ürün Grubu |
|-----|-----------|-----|-----------|
| M01 | Afiş Çerçeveleri | M15 | Germe Standlar |
| M02 | Kaldırım Panoları | M16 | Dijital Sunum Standları |
| M03 | Işıklı Ürünler | M17 | Yazı Tahtaları |
| M04 | Bilgilendirme Panoları | M18 | Centro |
| M05 | Poster Standlar | M19 | Mimari Yönlendirmeler |
| M06 | Broşür Standlar | M20 | Akrilik Ürünler |
| M07 | Dinamik Standlar | M21 | Outdoor Ürünler |
| M08 | Chrome Line | M22 | Hijyen Ürünleri |
| M09 | Tekstil Çerçeveler | M26 | Demir-Ahsap Ürünler |
| M10 | İlan Panoları | S01-S90 | Yardımcı Malzemeler |
| M11 | Masalar | T01-T99 | Ticari Mallar |
| M12 | Bariyer Sistemleri | PRJ | Proje/Özel ürünler |
| M13 | Teşhir&Vitrin Ürünler | | |
| M14 | Taşınabilir Fuar Standları | | |

### Fiyat Yapısı

```
Malzeme Maliyet€ (N) → EXW TR (O = N×1.9734) → Discounted (P=O×1.10) → Standard (Q=P×1.21)
```

**Kaskad çarpanı:** (1+0.04)×(1+0.15)×(1+0.10)×(1+0.50) = **1.9734**

**Parametreler:** wasteRate=4%, laborCost=15%, overhead=10%, profitMargin=50%

---

## OresQuote Mobile v1.19 — 5 Bot Motoru

Kaynak: `oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/lib/`

| Motor | Dosya | Kaskad Tabanı | Çıkış |
|-------|-------|---------------|-------|
| Tekstilbot | `tekstilbot.ts` | hamMaliyet (fire sonrası) | 4 varyant: yandan_led, zemin_led, pro, akrilik_led |
| Framebot | `framebot.ts` | rawTotal (ham toplam) | PFSS/PFRS snap frame |
| LLBS | `llbs.ts` | rawTotal (ham toplam) | SS/CT lightbox |
| Magnetbot | `magnet.ts` | hamMaliyet (fire sonrası) | Manyetik LED |
| A-Pano | `apano.ts` | hamMaliyet (fire sonrası) | A-Board |

### Kaskad Taban Farkı — KRİTİK

| Motor | Fire/İşçilik/GG tabanı |
|-------|----------------------|
| Tekstilbot, Magnetbot, A-Pano | hamMaliyet (fire sonrası toplam) |
| Framebot, LLBS | rawTotal (doğrudan ham toplam) |

---

## Yakın Standart Ebat Karşılaştırma

**Tetikleyici:** "yakın ebadı karşılaştır", "standart ebatla kıyasla"

### Adımlar
1. Verilen ölçüyü en yakın standarta eşle, mutlak farkı mm/% göster
2. Her iki fiyatı da ver (katalog standart + bot özel ebat)
3. Fark > %5 ise nedenini açıkla

### Standart Ebatlar
```
A-Pano:  B2=500×700 | A1=594×841 | B1=700×1000 | A0=841×1189 | B0=1000×1400
Frame/LLBS: A5=148×210 | A4=210×297 | A3=297×420 | A2=420×594 | A1=594×841 | A0=841×1189
            B3=350×500 | B2=500×700 | B1=700×1000 | B0=1000×1400
```

---

## Katalog Fiyat Karşılaştırması — Bot ↔ Katalog

### Standart Kodlu Ürün Satış Özeti — Katalog Fiyat Ek Kuralı

> ⚠️ **Kullanıcı tercihi:** Standart kodlu ürün özeti sorulduğunda, özet tablonun **en altına** katalog fiyat listesinden EXW, Discounted, Standard fiyatlarını ayrı karşılaştırma bloğu olarak ekle.

**Katalog fiyat okuma (zipfile+ET):**
```python
# Katalog: fiyat-listesi/CLAUDE Price-list +BOYA 12.04.2026.xlsx
# Sheet1: A=ProductCode, F=PosterSize, N=MalzemeMaliyet€, O=EXW, P=Discounted, Q=Standard
```

**Örnek çıktı formatı:**
```
┌─────────────────────────────────────────────────────┐
│ KATALOG KARŞILAŞTIRMASI                              │
│ M02 SWSD 35 070100 WP — Sidewalk Display 35mm B1    │
├─────────┬────────┬───────────┬────────┬────────────┤
│         │  EXW   │ Discounted│Standard│ Kaynak      │
├─────────┼────────┼───────────┼────────┼────────────┤
│ Katalog │ 43.20  │   47.52   │ 57.50  │ Fiyat liste │
│ Fatura  │  —     │   44.10   │  —     │ 2024 ort.   │
└─────────┴────────┴───────────┴────────┴────────────┘
```

---

## CBAM HESAPLAMA

### SEE Formülü (Eq 60)

```python
ae_direct  = fuel_tco2 / uretim_t
ae_indirect = elek_mwh * elek_EF / uretim_t  # Türkiye 0.434
m_alm   = alm_t / uretim_t
m_demir = demir_t / uretim_t

SEE_direct   = ae_direct + m_alm * SEE_alm + m_demir * SEE_demir
SEE_indirect = ae_indirect
SEE_total    = SEE_direct + SEE_indirect
```

### Türkiye Default Değerleri (IR 2025/2621)

| CN Kodu | Açıklama | 2026 (+10%) | 2027 (+20%) | 2028 (+30%) |
|---------|---------|------------|------------|------------|
| 7601 | Alüm. külçe | **1.87** | 2.04 | 2.21 |
| 76042990 | Alüm. profil | **4.116** | 4.49 | 4.86 |
| 7610 | Alüm. yapılar | **2.9414** | 3.21 | 3.48 |
| 76169990 | Diğer alüm. | **3.366** | 3.67 | 3.98 |
| 7308 | Demir/çelik yapılar | **6.072** | 6.62 | 7.18 |
| 73269098 | Diğer demir/çelik | **2.84141** | 3.10 | 3.36 |

```
mark-up: 2026×1.10, 2027×1.20, 2028+×1.30
ETS: 2026=85, 2027=95, 2028=105 €/tCO2
```

---

## Teknik Çizim Okuma Workflow

### PDF Teknik Çizim Bulma — Stok Kodundan Otomatik

> **2026-05-10 — Yeni workflow:** Stok kodu verildiğinde PDF çizimi + BOM ağacı + maliyet birlikte sunulabilir.

**ORES teknik çizimlerinin bulunduğu ana klasör:**
```
/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/
```

**Klasör yapısı örneği (M02 SWSD KA 35 A1 WP):**
```
/M02 Kaldırım Panoları/M02 SWSD KA 35 A1 WP/
├── M02 SWSD KA 35 A1 WP.SLDASM          ← SolidWorks montaj dosyası
├── M02 SWSD KA 35 A1 WP.SLDDRW          ← SolidWorks teknik çizim
├── M02 SWSD KA 35 A1 WP.pdf             ← PDF çıktı (32MB)
└── M02 SWSD KA 35 A1 WP MONTAJ ŞEMASI.pdf
```

**İş akışı:**
1. Stok kodu verilir (örn: `M02 SWSD KA 35 A1 WP`)
2. PDF dosyasını dosya sisteminden ara (`{STOK_KODU}.pdf`)
3. BOM Sheet3'ten toplam maliyet al
4. BOM Sheet1'den ürün ağacını listele
5. Tümünü kullanıcıya sun

**PDF bulma kodu:**
```python
import os
def find_product_pdf(base_path, product_code):
    for root, dirs, files in os.walk(base_path):
        if product_code + '.pdf' in files:
            return os.path.join(root, product_code + '.pdf')
    return None
```

### PDF → BOM Çıkarımı

---

## BOM HESAPLAMA

### Psc Formül Kuralları

| Birim | Psc Formülü |
|-------|-------------|
| m² | `=E*F*H` |
| mt | `=F*H` |
| kg | `=E*F*G*H` |
| adet | `=H` |

### Malzeme Yoğunlukları

| Malzeme | kg/m² |
|---------|-------|
| DKP sac 1mm | 7.85 |
| DKP sac 1.5mm | 11.78 |
| MDF Lam 18mm | 13.5 |
| Suntalam 18mm | 12.24 |
| Akrilik 2mm | 2.36 |

---

## Tetikleme Sinyalleri

- "BOM çıkar", "malzeme listesi", "maliyet hesapla", "fiyatlandırma"
- "CBAM hesapla", "SEE hesabı", "emisyon hesapla"
- "fiyat listesi", "özel ebat", "ürün fiyatı", "katalog fiyatı", "katalogla karşılaştır"
- "çizim analiz", "DXF oku", "PDF oku", "teknik çizim"
- "ORES Display", "oresdisplay", "display stand", "mobilya stand"
- "kod ne demek", "kısaltma anlamı", "WP nedir", "EL nedir"
- "model ekle", "OpenRouter", "provider değiştir" (hermes-agent skill'ine git)
- "memory dolu", "hafıza temizle", "karakter sayısı"

---

## Referans Dosyaları

| Dosya | İçerik |
|-------|--------|
| `references/teknik-malzeme-rehberi.md` | Alüminyum profiller, LED sistemleri, arkalık, ön koruma, boya, lazer kaynak, dış mekan kuralları, B1 sertifika |
| `references/oresquote-mobile-motors.md` | 5 bot motoru formülleri, kaskad taban farkları |
| `references/oresquote-pricing-engine.md` | OresQuote JS kaskad parametreleri |
| `references/ores-code-abbreviations.md` | Ürün/malzeme kod kısaltmaları |
| `references/hermes-desktop-setup.md` | Hermes CLI + Telegram kurulum |
| `references/hafiza-yonetimi.md` | Memory yönetimi, memory_char_limit ayarlama, OpenRouter model ekleme, gereksiz dosya temizleme |
| `references/bom-sheet1-vs-sheet3.md` (ores-excel-araclari) | Sheet1/Sheet3/Sheet2 farkı, BOM ağacı örneği, M02 SWSD KA 35 A1 WP detaylı bileşen listesi |

---

## İş Akışı

```
Kullanıcı isteği
     │
     ├─ Fiyat listesi → fiyat-listesi/CLAUDE Price-list +BOYA 12.04.2026.xlsx
     ├─ Ürün fiyatı → ORES_Product_Database.json veya fiyat listesi
     ├─ Özel ebat/malzeme → BOM hesaplama
     ├─ CBAM/SEE → CBAM formülleri
     └─ Teknik çizim → çizim okuma workflow + BOM
```