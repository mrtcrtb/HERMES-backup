---
name: ores-excel-araclari
description: ORES Excel dosyalarını okuma/yazma — openpyxl tercih edilen yöntem, zipfile+ElementTree alternatif. Katalog, Fatura Sheet2 min-max, BOM Sheet3 sorgulamaları için standart araçlar.
---

# ORES Excel Araçları

## Durum

**openpyxl kullanılabilir.** Tercih edilen yöntem openpyxl'dir. `zipfile + ElementTree` yalnızca openpyxl'in kurulu olmadığı durumlar için alternatiftir.

### openpyxl Kurulum (WSL / uv)
```bash
uv venv /tmp/xlenv --python 3.11
/tmp/xlenv/bin/pip install openpyxl et-xmlfile
```

openpyxl doğrulaması:
```python
import subprocess
result = subprocess.run(
    ["/tmp/xlenv/bin/python", "-c", """
import openpyxl
wb = openpyxl.load_workbook('dosya.xlsx')
print('Sheets:', wb.sheetnames)
print('OK')
"""],
    capture_output=True, text=True, timeout=30
)
print(result.stdout)
```

**Neden openpyxl?** Manuel `zipfile + ElementTree` yaklaşımı namespace prefix (`ns0:`), zlib sıkıştırma, ve unbound `r:id` hataları üretir. openpyxl doğrudan geçerli OOXML üretir.

## Okuma (zipfile + ElementTree — okuma içi

```python
import zipfile, xml.etree.ElementTree as ET

def read_xlsx(path, sheet_index=1):
    with zipfile.ZipFile(path) as z:
        ss = {}
        if 'xl/sharedStrings.xml' in z.namelist():
            tree = ET.parse(z.open('xl/sharedStrings.xml'))
            for i, si in enumerate(tree.getroot().findall(
                    './/{http://schemas.openxmlformats.org/spreadsheetml/2006/main}si')):
                t = si.find('.//{http://schemas.openxmlformats.org/spreadsheetml/2006/main}t')
                ss[i] = t.text if t is not None else ''
        fname = f'xl/worksheets/sheet{sheet_index}.xml'
        if fname not in z.namelist():
            return []
        tree = ET.parse(z.open(fname))
        rows = []
        for row in tree.getroot().findall(
                './/{http://schemas.openxmlformats.org/spreadsheetml/2006/main}row'):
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

Dönüş: `[[row], ...]` — ilk satır header olarak kullanılır.

## openpyxl ile Excel Yazma

openpyxl ile 3 sayfalı BOM analiz dosyası oluşturma:

```python
import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
ws1 = wb.active
ws1.title = "BOM Detay"
ws2 = wb.create_sheet("Özet & Fiyat")
ws3 = wb.create_sheet("Malzeme Fiyatları")
wb.save("/path/to/cikti.xlsx")
```

Detaylı şablon: `references/bom-analiz-excel-template.md`

## Katalog Excel → master-catalog.json

```bash
python katalog-to-master-catalog.py
# Girdi:  0OresDisplay_Price_Katalog_2468_FINAL.xlsx
# Çıktı: oresquote-claude-code/src/data/master-catalog.json
```

**Dikkat:** master-catalog.json fiyatları Excel'deki Discounted/Standard ile birebir aynı DEĞİL — her ürün ailesine göre farklı oranlar var (≈0.94× – 1.23×).

**5 motor (tekstilbot/framebot/llbs/magnet/apano) master-catalog.json'dan bağımsız çalışır** — boyut/malzeme/formül ile dinamik hesaplama yapar.

Güncelleme sonrası:
```bash
cd oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code
npm run build
```

## Dosya Yolları (sabit)

| Kaynak | Yol |
|--------|-----|
| Katalog Excel | `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx` |
| master-catalog.json | `…/oresquote-mobile-v1.19-claude-code-ready/…/src/data/master-catalog.json` |
| Fatura | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/2022-2026 Ürün Fatura listesi.xlsx` → Sheet2=min-max |
| BOM | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx` → Sheet3 |

## BOM Sheet1 vs Sheet3

| Sheet | Içerik | Kullanim |
|-------|--------|----------|
| Sheet1 | Ürün → alt bileşen detaylı ağaç | BOM ağacı için |
| Sheet3 | Ürün → toplam maliyet özeti | Maliyet sorgulama için |

Detaylı: `references/bom-sheet1-vs-sheet3.md`

## BOM Analiz Excel (3 sayfa) — Şablon

Şablon + VS DrawerBase V3 örneği: `references/bom-analiz-excel-template.md`

Özet konvansiyon: `BOM_Analiz_{CIZIM_NO}_{URUN_ADI_KISA}.xlsx`

**Kilidi dersler:**
- Kg = `Psc × ÖzgülAğ` (adet ÇARPMAZ)
- Psc zaten adet dahil toplam m²/mt'yi içerir
- Renk stilleri: HEADER_FILL=`4472C4`, ORANGE_FILL=`FFC000`

## Kullanım Örnek

```python
# Fatura min-max vs Katalog EXW/Standard karşılaştırması
data = read_xlsx(fatura_path, 2)   # Sheet2 = min-max
katalog_data = read_xlsx(katalog_path, 1)

# BOM analiz Excel oluşturma
# references/bom-analiz-excel-template.md bak
```
