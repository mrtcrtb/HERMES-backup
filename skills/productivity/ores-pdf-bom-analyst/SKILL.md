---
name: ores-pdf-bom-analyst
description: "ORES teknik PDF çizimlerini analiz eder ve BOM ağacı ile eşleştirir. Ürün stok kodu verildiğinde PDF çizimi + malzeme listesi + maliyet raporu hazırlar."
version: 1.0.0
author: Hermes Agent (Murti için özelleştirilmiş)
license: MIT
metadata:
  domain: ores-display
  language: tr
  hermes:
    tags: [PDF, BOM, ORES, teknik-çizim, malzeme-listesi, maliyet-analizi]
---

# ORES PDF & BOM Analist Skill

## Genel Bakış

Bu skill, ORES ürünlerinin teknik PDF çizimlerini analiz eder ve BOM (Bill of Materials) ağacıyla eşleştirir. Stok kodu verildiğinde:
- PDF çizimini açar
- Malzeme listesini (BOM) çıkarır
- Çizimdeki parçaları BOM ile eşleştirir
- Maliyet raporu hazırlar

## Araçlar

### BOM Excel — Çok Katmanlı Yapı Desenleri

BOM Excel dosyaları **kaynağa göre farklı yapılar** kullanır. Genel desen:

| Kaynak / Proje | Sheet1 | Sheet2 |
|---|---|---|
| **ORES Karbon Ayak izi (BOM.xlsx)** | Malzeme fiyatları listesi (Malzeme Kodu, Birim, Birim€) | Ürün ağacı (Parça, Malzeme Kod, En, Boy, Psc, BirimFiyat, Toplam, Kg) |
| **Ores Katalog fiyat Excel** | Ürün satırları (A–P kolonları) | Min–Max fiyatlar |
| **Bohnacker projesi (VS DrawerBase)** | Malzeme fiyat listesi (Malzeme Kodu, Malzeme Adı, Birim, Birim€) | **Detaylı BOM**: Parça adı, Malzeme Kodu, En(Boy), Özg.Ağ., Psc, Birim, BirimFiyat€, Toplam€, FireDahil€, Kg, Açıklama |

**Tespit yöntemi:** İlk satır header'ını oku — "Parça Adı" ve "Özg.Ağ." varsa Sheet2 detaylı BOM'dur.

### BOM Excel — Kg Hesaplama Kritik Formülü

**❗ Doğru formül:** `Kg = Psc × ÖzgülAğ` (adet çarpmaz!)

Psc sütunu **zorunlu alan başına toplam m²/mt miktarını** zaten içerir
(örn. 8 adet çekmece ön panel → Psc = 1.315720 m², bu 8 adedin toplamı).

Yanlış: `Kg = Psc × Adet × ÖzgülAğ` → ~3× fazla ağırlık hesaplar.

```python
# BOM m² malzeme kg hesabı (doğru)
kg = round2(psc * ozgul_ag_kg_m2)   # adet ÇARPM A

# BOM mt (metre) malzeme kg hesabı
# metraj × özgül ağırlık yoksa kg = 0 (metal profiller için)

# BOM adet/set malzeme kg hesabı
# genellikle kg = 0 (vidas, somun, rondela vb.)
```

### PDF Çizimi Açma
```bash
# PDF venv: ~/.hermes/pdf-venv/
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
doc = pymupdf.open('ürün.pdf')
page = doc[0]
pix = page.get_pixmap(matrix=pymupdf.Matrix(2.0, 2.0))  # 2x zoom
pix.save('/tmp/çizim.png')
doc.close()
"
```

### BOM Excel Okuma
```python
import zipfile, xml.etree.ElementTree as ET

def read_xlsx(path, sheet_index=1):
    with zipfile.ZipFile(path) as z:
        ss = {}
        if 'xl/sharedStrings.xml' in z.namelist():
            tree = ET.parse(z.open('xl/sharedStrings.xml'))
            for i, si in enumerate(tree.getroot().findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si')):
                t = si.find('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')
                ss[i] = t.text if t is not None else ''
        
        if f'xl/worksheets/sheet{sheet_index}.xml' not in z.namelist():
            return []
        
        tree = ET.parse(z.open(f'xl/worksheets/sheet{sheet_index}.xml'))
        rows = []
        for row in tree.getroot().findall('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
            cells = []
            for c in row.findall('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}c'):
                t_attr = c.get('t', '')
                v = c.find('{http://schemas.openxmlformats.org/spreadsheetml/2006/main}v')
                if v is None:
                    cells.append('')
                elif t_attr == 's':
                    cells.append(ss.get(int(v.text), ''))
                else:
                    cells.append(v.text)
            rows.append(cells)
    return rows
```

## Dosya Yolları

| Dosya | Yol |
|-------|-----|
| BOM Excel | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx` |
| PDF Çizimler | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/` |
| PDF venv | `~/.hermes/pdf-venv/` |

## İş Akışı

### Adım 1: PDF Çizimini Bul
1. Stok kodundan `.pdf` dosyasını ara
2. Klasör yapısı: `/M02 Kaldırım Panoları/{STOK_KODU}/{STOK_KODU}.pdf`

### Adım 2: BOM Ağacını Çıkar
1. Sheet3'ten ürün bilgisi ve toplam maliyet al
2. Sheet1'den alt bileşenleri listele

### Adım 3: Çizimi Analiz Et
1. PDF'i PNG'ye çevir (2x zoom)
2. Çizimdeki parça numaralarını oku
3. Parça isimlerini çıkar

### Adım 4: Eşleştir ve Raporla
1. Çizim parçalarını BOM ile eşleştir
2. Eksik parçaları işaretle
---

## KRITIK: SIP vs BOM Naming Farki

SIP siparislerindeki urun kodlari (satis kodlari) ile BOM'daki urun kodlari (uretim kodlari) farkli naming convention kullanir:

| Kaynak | Ornek |
|--------|-------|
| SIP (Satis) | `M02 SWSD STORMDUO 35 A1 WP R9005` |
| BOM (Uretim) | `M02 CITY SWSD35 A1 R9005 WP` |

**Cozum:** Kod eslestirme icin normalizasyon + skor bazli matching sart.

### Eslestirme Algoritmasi

```python
import re
from collections import defaultdict

def normalize_code(code):
    """Kodu normalize eder - buyuk harf, gereksiz karakterler kaldirilir"""
    if not code:
        return ''
    code = str(code).upper()
    code = re.sub(r'[-/\s]+', ' ', code)  # Tire, slash, bosluk normalize
    return ' '.join(code.split()).strip()

def eslestir_kod(sip, bom):
    """SIP satis kodunu BOM uretim koduna eslestirir"""
    sip_norm = normalize_code(sip)
    bom_norm = normalize_code(bom)
    
    # Tam eslesme
    if sip_norm == bom_norm:
        return True
    
    # Bir kod digerinin icinde
    if sip_norm in bom_norm or bom_norm in sip_norm:
        return True
    
    # Temel kod karsilastirmasi (alfanumerik sadece)
    sip_base = ''.join(c for c in sip_norm if c.isalpha() or c.isdigit())[:15]
    bom_base = ''.join(c for c in bom_norm if c.isalpha() or c.isdigit())[:15]
    return sip_base == bom_base
```

---

## Depo Ciktisi Hesaplama

Siparis adedi x BOM miktari = Toplam malzeme ihtiyaci:

```
Siparis: M02 SWSD KA 35 A1 WP x 2 adet

BOM (1 adet icin):
  H01 04 W35 6150 PRES......... 3.2 mt
  H01 11 35 6100 MEV1......... 6.4 mt

x 2 adet
─────────────────
  H01 04 W35 6150 PRES......... 6.4 mt
  H01 11 35 6100 MEV1......... 12.8 mt
```

### Toplu Depo Ciktisi (Python)

```python
import openpyxl
from collections import defaultdict

BOM_PATH = '/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Urun Bom Listeleri ve Malzeme fiyatları.xlsx'
SIP_PATH = '/mnt/c/Users/mrtcr/Downloads/Siparis_listesi 19.hafta.csv'

# SIP'ten urun kodlarini al (ilk 20)
siparisler = {}
with open(SIP_PATH, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    headers = next(reader)
    for i, row in enumerate(reader):
        if i >= 20:
            break
        urun_kodu = row[6].strip() if len(row) > 6 else ''
        siparis_no = row[2].strip() if len(row) > 2 else ''
        miktar = float(row[9].replace(',', '.')) if len(row) > 9 and row[9] else 1
        if urun_kodu:
            siparisler[urun_kodu] = {'siparis_no': siparis_no, 'miktar': miktar}

# BOM tarama
wb = openpyxl.load_workbook(BOM_PATH, read_only=True, data_only=True)
sheet = wb[wb.sheetnames[0]]

bom_malzemeleri = defaultdict(list)
siparis_bom_eslesme = {}

for row in sheet.iter_rows(min_row=2):
    urun_kodu = str(row[0].value).strip() if row[0].value else ''
    if not urun_kodu:
        continue
    
    for sip_kod in siparisler.keys():
        if eslestir_kod(sip_kod, urun_kodu):
            siparis_bom_eslesme[sip_kod] = urun_kodu
            break
    
    if sip_kod in siparis_bom_eslesme:
        malzeme_kodu = str(row[3].value).strip() if row[3].value else ''
        if malzeme_kodu:
            bom_malzemeleri[urun_kodu].append({
                'kod': malzeme_kodu,
                'adi': str(row[4].value) if row[4].value else '',
                'birim': str(row[5].value) if row[5].value else 'adet',
                'miktar': float(row[6].value) if row[6].value else 0
            })

wb.close()

# Toplam depo ciktisi
depo = defaultdict(lambda: {'kod': '', 'adi': '', 'birim': '', 'toplam': 0, 'siparisler': []})
for sip_kod, bom_kod in siparis_bom_eslesme.items():
    sip_miktar = siparisler[sip_kod]['miktar']
    for malzeme in bom_malzemeleri.get(bom_kod, []):
        key = malzeme['kod']
        toplam_miktar = malzeme['miktar'] * sip_miktar
        if not depo[key]['kod']:
            depo[key] = {
                'kod': malzeme['kod'],
                'adi': malzeme['adi'],
                'birim': malzeme['birim'],
                'toplam': toplam_miktar,
                'siparisler': [f"{siparisler[sip_kod]['siparis_no']} ({sip_miktar} ad)"]
            }
        else:
            depo[key]['toplam'] += toplam_miktar
            depo[key]['siparisler'].append(f"{siparisler[sip_kod]['siparis_no']} ({sip_miktar} ad)")

# CSV'ye kaydet
import csv
with open('/mnt/c/Users/mrtcr/Documents/HERMES/Uretim_Takip/data/depo_ciktisi.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['Stok Kodu', 'Malzeme Adi', 'Birim', 'Toplam Miktar', 'Siparisler'])
    for kod, data in sorted(depo.items()):
        writer.writerow([kod, data['adi'], data['birim'], round(data['toplam'], 2), '; '.join(data['siparisler'][:5])])

print(f"Toplam depo kalemi: {len(depo)}")
```

---

## BOM Excel Yazma — openpyxl Tercih Edilmeli

Manuel `zipfile + ElementTree` yaklaşımı başarısız oldu — ElementTree `ns0:` namespace prefixleri, unbound `r:id`, ve zlib sıkıştırma hataları üretiyor. **openpyxl** kullan.

### openpyxl ile 3 Sayfalı BOM Analiz Exceli

```python
# /tmp/xlenv/bin/python — openpyxl 3.1.5 + et-xmlfile 2.0.0 kurulu
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# Sayfa 1: BOM Detay
ws1 = wb.active
ws1.title = "BOM Detay"
# ... (veri yazılır)

# Sayfa 2: Özet & Fiyat
ws2 = wb.create_sheet("Özet & Fiyat")

# Sayfa 3: Malzeme Fiyatları
ws3 = wb.create_sheet("Malzeme Fiyatları")

wb.save("/path/to/cikti.xlsx")
```

### Doğrulama
```python
import subprocess
result = subprocess.run(
    ["/tmp/xlenv/bin/python", "-c", """
import openpyxl
wb = openpyxl.load_workbook('/path/to/cikti.xlsx')
print('Sheets:', wb.sheetnames)
print('Sheet1 rows:', wb.active.max_row)
print('OK')
"""],
    capture_output=True, text=True, timeout=30
)
print(result.stdout)
```

### Çıktı Dosyası Konvansiyonu
```
BOM_Analiz_{CIZIM_NO}_{URUN_ADI_KISA}.xlsx
# Örnek: BOM_Analiz_71096623_VS_DrawerBase.xlsx
```

### BOM Excel — Namespace Prefix Pitfall

| Sheet | Icerik | Sutunlar |
|-------|--------|----------|
| Sheet1 | BOM Detaylari (146K satır) | Urun Kodu, Urun adi, Kullanilan Malzeme Kod, Miktar, Birim€ |
| Sheet2 | Min-Max Fiyatlar | Stok Kodu, Min Fiyat, Max Fiyat |
| Sheet3 | Urun Maliyet Ozeti | Urun Kodu, Toplam Malzeme Maliyeti |

**Not:** Sheet1'de 16,637 benzersiz urun var. Tam tarama ~5 dakika surer, ilk 5000 satir ~30 saniye.

---

## Uretim Takip Sistemi

Web tabanli uretim takip sistemi: `/mnt/c/Users/mrtcr/Documents/HERMES/Uretim_Takip/index.html`

Ozellikler:
- Siparisler tablosu (Sip.No, Urun Kodu, Musteri, Miktar)
- Is Emri butonu -> BOM malzeme listesi gorunur
- PDF butonu -> Teknik cizim acar (local dosyadan)
- Depo Ciktisi tablosu (toplam malzeme ihtiyaclari)

Dosya yapisi:
```
Uretim_Takip/
├── index.html                    # Web arayuzu
├── data/
│   ├── depo_ciktisi.csv         # Hesaplanmis malzeme ihtiyaclari
│   ├── siparis_bom_eslesme.json # Siparis-BOM eslesmeleri
│   └── bom_urunleri.json        # Tum BOM urunleri (20MB)
├── cizimler/                    # PDF cizimler buraya konur
└── bom_eslestirici.py           # Eslestirme scripti
```

**Kullanim:**
1. `index.html` tarayicida ac
2. SIP CSV'si otomatik yuklenir (veya manuel yukle)
3. Is Emri'ne tikla -> Siparis adedi x BOM hesaplanir
4. Depo Ciktisi sekmesinde toplam malzeme listesi

---

## Uretim Takip Sistemi

Web tabanlı üretim takip sistemi: `/mnt/c/Users/mrtcr/Documents/HERMES/Uretim_Takip/index.html`

### HTTP Sunucu Başlatma
```bash
cd /mnt/c/Users/mrtcr/Documents/HERMES/Uretim_Takip
python3 -m http.server 8080 &
```

### Özellikler
- **Siparişler tablosu** — Sip.No, Ürün Kodu, Müşteri, Miktar, Durum (eşleşme %), İş Emri, PDF
- **İş Emri butonu** — Modal açılır, BOM malzeme listesi + sipariş adedi × BOM hesabı
- **PDF butonu** — iframe ile teknik çizim gösterir (yoksa "PDF Çizimi Yok" mesajı)
- **Depo Çıktısı sekmesi** — Tüm siparişlerin toplam malzeme ihtiyaçları (agragate)

### Dosya Yapısı
```
Uretim_Takip/
├── index.html                    # Web arayüzü (tablo + modal)
├── data/
│   ├── depo_ciktisi.csv         # Hesaplanmış malzeme ihtiyaçları (163 kalem)
│   ├── siparis_bom_eslesme.json # Sipariş-BOM eşleşmeleri (6 eşleşen ürün)
│   └── bom_urunleri.json        # Tüm BOM ürünleri (20MB, tarayıcıya yüklenmez)
├── cizimler/                    # PDF çizimler buraya konur
└── bom_eslestirici.py           # SIP→BOM eşleştirme scripti
```

### PDF Eşleştirme Mantığı (index.html içinde)
Ürün kodları doğrudan PDF dosya adlarıyla eşleşmez — ürün ailesine göre mapping gerekir:

```javascript
const pdfMapping = {
    'M02 SWSD STORMDUO 35 A1 WP R9005': 'M02 SWSD 35 060084 A1 WP.pdf',
    'PFSS': 'PFSS 28 A3.pdf',
    'M99 PIZZA': 'Pizza Broşür standı - çizim.pdf',
    'SWRD': 'SWRD 46 100140 WP INGILIZCE.pdf',
    'QC3648': null,  // PDF yok
    'QC4060': null   // PDF yok
};

function findPdfForProduct(kodu) {
    const upper = kodu.toUpperCase();
    for (const [key, pdf] of Object.entries(pdfMapping)) {
        if (upper.includes(key.toUpperCase())) return pdf;
    }
    return null;
}
```

### Mevcut PDF Çizimler (cizimler/ klasöründe)
| Dosya | Ürün ailesi |
|-------|------------|
| `M02 SWSD 35 042060 WP.pdf` | SWSD Stormduo 35 |
| `M02 SWSD 35 060084 A1 WP.pdf` | SWSD Stormduo 35 A1 |
| `PFSS 28 A3.pdf` | PFSS ürünleri |
| `Pizza Broşür standı - çizim.pdf` | PIZZA broşür standları |
| `SWRD 46 100140 WP INGILIZCE.pdf` | SWRD su depolu |

### BOM Eşleştirme Sonuçları (19.hafta.csv — ilk 20 sipariş)
| SIP Kodu | BOM Kodu | Skor |
|---------|----------|------|
| M99 PIZZA FN-11B 04760 | H10 PIZZA FN-11B KRK 04760 HAM | 54.7% |
| M02 SWSD STORMDUO 35 A1 WP R9005 | H10 92 SWSD KA 35 A1 R9005 | 62.0% |
| M02 SWRD 35 060170 WP R9005 | M02 SWRD 35 060084 WP R9005 | 68.0% |
| M01 QC3648SLV DMT | M01 QC3648SLV DMT | 100% |
| M01 QC4060BLK DMT | M01 QC4060BLK DMT | 100% |
| M01 PFSS 32 11x17 DT V S | M01 PFSS 32 11x17 DT V S | 100% |

**Not:** SIP satış kodları ile BOM üretim kodları farklı naming kullanır. Fuzzy matching şart.

### İş Emri Modalı (BOM Detayı)
İş Emri'ne tıklayınca modal'da gösterilen bilgiler:
- Sipariş No, Ürün Kodu
- BOM Eşleşme kodu ve skor
- Malzeme listesi: Stok Kodu, Malzeme Adı, Birim, Miktar × Sipariş Adedi

---

## Örnek Proje: Bohnacker — VS DrawerBase V3 Satin Pink 53

**Kaynak dosyalar:**
- PDF: `bohnacker_wood_corian/1_71096623_VS DRAWER BASE V3 HINT OF PINK HG.pdf` (4 sayfa)
- BOM Excel: `bohnacker_wood_corian/01_71096623_VS_DRAWER_BASE_V3_HOP_HG_BOM.xlsx` (Sheet1=malzeme fiyat, Sheet2=detaylı BOM)

**Ürün bilgileri:**
- Çizim No: 71096623 (Arch: VDB4-V3-HoPHG)
- Müşteri: Victoria's Secret / Bohnacker
- Boyutlar: 1346 × 622 × 965 mm (53" × 24.5" × 38")
- Parça: 4 çekmeceli drawercase, Hint of Pink HG lake boya, Thermoform PVC HG kaplama

**BOM'dan çıkarılan katagoriler:**
1. **KASA GÖVDE** — Ham MDF 18mm (üst/alt/yan paneller)
2. **ARKA PANEL** — Ham MDF/HDF 6mm
3. **ÇEKMECE KUTULARI ×4** — Kontrplak 12mm (ön/arka/yan), HDF 3mm (taban), Thermoform PVC HG (yüzey)
4. **SHROUD ÜST KABUK** — Thermoform PVC HG 3.68m × 0.53m
5. **LAKE BOYA** — Hint of Pink HG, 8.5 m²
6. **KENAR BANDI** — PVC 1mm Hint of Pink, 11.5 mt
7. **FOREX/PVC** — Sintra 6mm + 3mm destek
8. **DONANIM** — Çekmece rayı, Alüminyum köşebent, LED strip, vidalar, somunlar
9. **BY OTHERS** — Tekerlek (maliyete dahil değil)

**PDF sayfa analizi:**
- Sayfa 1: ISO VIEW, malzeme/finish schedule tablosu
- Sayfa 2: FRONT/TOP/RIGHT görünüşler, boyutlar (inch)
- Sayfa 3: BACK VIEW, kesitler, detaylar
- Sayfa 4: **EXPLODED VIEW** — parça listesi (ITEM, OPS, DESCRIPTION, PART NUMBER, QTY)

**PDF'den Parts List çıkarma:** pymupdf ile Sayfa 4'teki tablo metni parçalar:
```
71096623.BASE   53" DRAWER BOX ASSY           1
71096623.DB     SHROUD BLANK 12L, SATIN PINK   4
SCW.1/4-20X1    SCREW 1/4-20X1" PHD ZC        16
SCW.DW.06X1-1/4 Vida Drywall #6×1-1/4"         6
...
```

**Maliyet özeti:**
| Kalem | Tutar |
|---|---|
| Toplam Malzeme | €308.23 |
| Fire (%4) | €12.33 |
| **Toplam (fire dahil)** | **€320.55** |
| Ağırlık | 70.08 kg |
| Birim Satış (komisyon %10 dahil) | ~€353 |

**Çıktı Excel:** `bohnacker_wood_corian/BOM_Analiz_71096623_VS_DrawerBase.xlsx` — 3 sayfa (BOM Detay, Özet & Fiyatlandırma, Malzeme Fiyatları)

## PDF Metin Cikarma (pymupdf)

```bash
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf

doc = pymupdf.open('urun.pdf')
print(f'PDF pages: {len(doc)}')

# Her sayfadan metin cikar
for i in range(len(doc)):
    page = doc[i]
    text = page.get_text()
    if text.strip():
        print(f'=== Page {i+1} ===')
        print(text[:2000])
doc.close()
"
```

**Onemli:** PDF cizimlerinde metin layer'i var! pymupdf ile cizimdeki parca listesi, olculer, toleranslar okunabilir.

### BOM Excel Yazma — Namespace Prefix Pitfall

Excel XLSX dosyasını sıfırdan yazarken `xml.etree.ElementTree` otomatik prefix atar (`ns0:`, `ns1:`...). XML declaration sonrası doğrudan namespace varsa ET düzgün yazar, ama `xmlns:r` bildirimi **explicit** eklenmezse `r:id` attributu "unbound prefix" hatası verir.

```python
# workbook.xml için doğru:
r_ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
root = ET.Element(f"{{{ns}}}workbook")
root.set("xmlns:r", r_ns)   # ← BUNU EKLE, yoksa r:id hatası
s = ET.SubElement(root, f"{{{ns}}}sheet", name=name, sheetId=str(i),
                  **{f"{{{r_ns}}}id": rid})
```

Bunun dışında, `.xlsx` dosyası `zipfile.ZIP_DEFLATED` ile yazılır ve **zlib ile sıkıştırılır** — ham byte değil. Tüm dosyalar doğrudan ZIP'e sıkıştırılmış yazılır.

### PDF Rapor Olusturma

### HTML + PDF Donusturme
```bash
# weasyprint gerekli
uv pip install --python ~/.hermes/pdf-venv/bin/python weasyprint

# HTML'den PDF'e
~/.hermes/pdf-venv/bin/python3 -c "
import weasyprint
weasyprint.HTML(filename='rapor.html').write_pdf('rapor.pdf')
"
```

### Rapor Cikti Klasoru
```
/mnt/c/Users/mrtcr/Documents/HERMES/Ozel projeler/
```

## Ornek Rapor Formati

```
# M02 SWSD KA 35 A1 WP - Analiz Raporu

## Urun Bilgisi
| Alan | Deger |
|------|-------|
| Stok Kodu | M02 SWSD KA 35 A1 WP |
| Urun Adi | SWING 35W A1/20x40 KUTU PRF.AYK/ALT+YAY R9005/ UST CERCEVE ELOKSALLI |
| Toplam Maliyet | EUR37.78 |

## PDF Cizimi
- Sayfa sayisi: 13
- Cizim dosyasi: /mnt/c/.../M02 SWSD KA 35 A1 WP.pdf

## BOM Agaci (24 bilesen)

| # | Malzeme Kodu | Malzeme Adi | Miktar | BirimEUR | ToplamEUR |
|---|-------------|-------------|--------|--------|---------|
| 1 | H10 06 A1 01121 9005 | U LAMA CERCEVE OZEL A1 RAL 9005 | 1 | 2.56 | 2.56 |
| 2 | H10 92 SWSD KA 35 A1 HAM | KARKAS AYAK 20x40 KUTU PRF. | 1 | 2.93 | 2.93 |
| ... | ... | ... | ... | ... | ... |

**Toplam:** EUR37.78

## Cizim-BOM Eslestirme
| Cizim Parrasi | BOM Kodu | Durum |
|---------------|----------|-------|
| [Parca 1] | H10 06 A1... | Eslesti |
| [Parca 2] | H10 92 SWSD... | Eslesti |
