# BOM Analiz Excel Şablonu — VS DrawerBase V3 Örneği

## Çıktı Dosyası Konvansiyonu
```
BOM_Analiz_{CIZIM_NO}_{URUN_ADI_KISA}.xlsx
```

## 3 Sayfa Yapısı

### Sayfa 1: "BOM Detay"
Kolonlar: #, Parça Adı, Malzeme Kodu, En(cm), Boy(cm), Psc(m²), Birim, Özg.Ağ.(kg/m²), Kg, Birim€€, Toplam€, Fire€€, Açıklama

### Sayfa 2: "Özet & Fiyat"
- Ürün başlığı, çizim no, müşteri
- Toplam malzeme tutarı
- Fire (%4) hesabı
- Komisyon (%10) dahil toplam
- Kg ağırlık
- TL karşılığı (kur ile)

### Sayfa 3: "Malzeme Fiyatları"
Kategorilere göre gruplanmış malzeme birim fiyatları

## openpyxl Script Yapısı (Kilidi Dersler)

### Doğru Kg Formülü
```
Kg = Psc × ÖzgülAğ   # adet ÇARPMAZ
```
BOM'da Psc sütunu zaten adet dahil toplam m²'yi içerir.

### Renk Stilleri
```python
HEADER_FILL = PatternFill("solid", fgColor="4472C4")   # Mavi header
ORANGE_FILL = PatternFill("solid", fgColor="FFC000")   # Özet satırı
LIGHT_BLUE = PatternFill("solid", fgColor="DDEBF7")    # Alternatif satır
```

### Kolon Genişlikleri
```python
col_widths = [4, 40, 20, 10, 10, 12, 8, 12, 10, 12, 12, 12, 40]
for i, w in enumerate(col_widths, 1):
    ws.column_dimensions[get_column_letter(i)].width = w
```

### Para Birimi Formatı
```python
# €€ için sayı formatı
cell.number_format = '#,##0.00 "€"'
```

## Kaynak: Bohnacker Projesi
- BOM Excel: `bohnacker_wood_corian/01_71096623_VS_DRAWER_BASE_V3_HOP_HG_BOM.xlsx` (Sheet1=malzeme fiyat, Sheet2=detaylı BOM)
- PDF: `bohnacker_wood_corian/1_71096623_VS DRAWER BASE V3 HINT OF PINK HG.pdf`
- Çizim No: 71096623
- Ürün: VS DrawerBase V3 Satin Pink 53 (Victoria's Secret / Bohnacker)
- BOM: 22 kalem, €308.23 toplam, €320.57 fire dahil, 70.08 kg
- Kur: 1 EUR = 51 TL, fire=%4, komisyon=%10

## Alternatif: Tek satır Python ile openpyxl doğrulama
```python
import subprocess
result = subprocess.run(
    ["/tmp/xlenv/bin/python", "-c", """
import openpyxl
wb = openpyxl.load_workbook('BOM_Analiz_71096623_VS_DrawerBase.xlsx')
print('Sheets:', wb.sheetnames)
ws1 = wb['BOM Detay']
print('Sheet1 rows:', ws1.max_row, 'cols:', ws1.max_column)
print('OK')
"""],
    capture_output=True, text=True, timeout=30
)
print(result.stdout)
```
