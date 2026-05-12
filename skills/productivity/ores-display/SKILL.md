---
name: ores-display
description: "ORES Display ürün maliyeti sorgulama, BOM analizi, PDF teknik çizim görüntüleme, JPK fotoğraf URL'leri, OresQuote fiyat hesaplama, CBAM hesaplaması ve SAMET rakip analizi. Murti için özelleştirilmiş."
author: Murti
version: 8.0
license: MIT
metadata:
  hermes:
    tags: [ores, display, bom, pdf, teknik-çizim, maliyet, cbam, rakip, samet]
    domain: ores-display
    language: tr
---

# ORES Display Skill v5

## Ürün Aileleri Özeti (BOM Sheet3: 16,635 ürün)

### Ana Kategoriler (M01-M99)

| Prefix | Ürün Grubu | Örnek | Sayı | Detay Dosyası |
|--------|-----------|-------|------|---------------|
| M01 | Snap Frame | PFSS, PFRS | 3,222 | `references/m01-snap-frame.md` |
| M02 | A-Pano | SWSD, SWRD | 682 | `references/m02-apano-bom.md` |
| M03 | LED Lightbox | LLBS, CLD, ESLD | 750 | `references/m03-led-lightbox.md` |
| M04 | Bilgilendirme Panoları | MBS, MBR, DMSR | 185 | `references/m04-bilgilendirme.md` |
| M05 | Combo Display Stand | PSRD, PSSD, DCS | 227 | `references/m05-combo-display.md` |
| M06 | Broşür Standları | BS, BRTT, SWP | 123 | `references/m06-brosur-stand.md` |
| M07 | Dinamik Broşür Stand | DB, DPR1, MD | 96 | `references/m07-dinamik-brosur.md` |
| M08 | Krom Bilgilendirme | MBC, PFSS | 16 | `references/m08-krom-bilgi.md` |
| M09 | Tekstil Stand | FF17-FF200 | 1,485 | `references/m09-textile-frame.md` |
| M10 | Notice Board | SC, PS, DS | 607 | `references/m10-notice-board.md` |
| M11 | Pano ve Özel Teşhir | Pano, ORM, KNP | 119 | `references/m11-pano-teshhir.md` |
| M12 | Bariyer Sistemleri | BR, CF | 47 | `references/m12-bariyer.md` |
| M13 | Slatwall Paneller | SC, SCD, SCS | 124 | `references/m13-slatwall.md` |
| M14 | Banner ve Poster | BB, EB, BAN | 73 | `references/m14-banner-poster.md` |
| M15 | Germe Akrilik | GPSA, GPSE | 16 | `references/m15-germe-akrilik.md` |
| M16 | iPad/Tablet Stand | CIP, EPADC | 16 | `references/m16-ipad-stand.md` |
| M17 | Yazı Tahtası | CBF, CBDT, WAP | 218 | `references/m17-yazitahtasi.md` |
| M18 | Centro Stand | CFP, C, CP | 327 | `references/m18-centro.md` |
| M19 | Yönlendirme Tabela | DSY, ASY, Post | 445 | `references/m19-yonlendirme.md` |
| M20 | Akrilik Levha | AC, LH, BHE | 514 | `references/m20-akrilik.md` |
| M21 | Pylon ve Şemsiye | PYLON, DOME | 106 | `references/m21-pylon.md` |
| M22 | Vitrifiye ve Ayna | VBR, VFRD, AC | 235 | `references/m22-vitrifiye.md` |
| M26 | Özel Proje Standları | PRJ | 168 | `references/m26-ozel-proje.md` |
| M99 | Gıda ve Perakende Teşhir | CHERY, PIZZA | 363 | `references/m99-gida-teshhir.md` |

### Yardımcı Malzemeler (S00-S99)

| Prefix | Malzeme Grubu | Örnek |
|--------|---------------|-------|
| S01 | Alüminyum Profil | Alt kapak, üst kapak |
| S02 | PVC/Polistiren | Arkalık |
| S03 | Sac Malzeme | Galvaniz, DKP |
| S04 | MDF/Laminite | Mobilya gövde |
| S05/S06 | Vida/Köşebent | Montaj |
| S07 | Rondo Köşe | SWSD/SWRD |
| S09 | Demir Profil | Taban, destek |
| S10 | L/U Lama | Swing profili |
| S12 | Taban Sacı | SWSD/SWRD |

### Temel Ürün Kodlama Mantığı

- **PFSS** = Köşe gonye (kare) — M01 serisi
- **PFRS** = Rondo (yuvarlak) — M01 serisi
- **SWSD** = Swing Double (çift taraflı salıncak) — M02 serisi
- **SWRD** = Swing Rondo (yuvarlak köşe) — M02 serisi
- **WP** = WaterProof (dış mekan) — su geçirmez conta + EPDM
- **GLV** = Galvaniz (arkalık) — dış mekan zorunlu
- **LLBS** = LED Light Box Snap — M03 serisi

## Önemli Kurallar

### Fiyat Kaynakları (Güvenilirlik Sırası)
1. **BOM Excel** → Sheet3 (ürün maliyeti)
2. **HERMES katalog dosyaları** → oresquote-motor pricing JSON'ları
3. **OresQuote hesabı** → Motor kodları ile hesapla
4. **Fatura Excel** → Sheet2 (min-max aralığı)

### Görsel Türleri
| İstenen | Kaynak | Yöntem |
|---------|--------|--------|
| **Teknik çizim** | PDF dosyası | pymupdf → PNG |
| **Ürün fotoğrafı** | JPK URL | `https://jpk.com.tr/{ürün-kodu}.jpg` |
| **Montaj şeması** | PDF MONTAJ ŞEMASI.pdf | pymupdf → PNG |

### Notion Kullanımı
- ✅ **Notion'dan al:** Teknik özellikler, boyutlar, malzeme detayları
- ❌ **Notion'dan alma:** Fiyatlar, çarpanlar, maliyet hesaplamaları

---

## Aktivasyon Kriterleri

Şu kelimelerden biri geçtiğinde bu skill'i yükle:
- "maliyet", "fiyat", "BOM", "CBAM", "ores", "display"
- "OresQuote", "çizim oku", "fatura", "katalog"
- "PDF çizim", "teknik çizim", "stok kodu çizim", "ürün ağacı"
- "JPK", "fotoğraf", "ürün resmi"
- "rakip", "SAMET", "karşılaştır", "competitor"

---

## Temel Dosya Yolları

| Dosya | Yol |
|-------|-----|
| **BOM Excel** | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/Karbon Ayak izi/Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx` |
| **Fatura Excel** | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/2022-2026 Ürün Fatura listesi.xlsx` |
| **Katalog Excel** | `/mnt/c/Users/mrtcr/Documents/HERMES/fiyat-listesi/0OresDisplay_Price_Katalog_2468_FINAL.xlsx` |
| **Teknik Çizimler** | `/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/` |

---

## Excel Yapısı

### BOM Excel
- **Sheet1:** Ürün → alt bileşen (detaylı ağaç)
  - Sütunlar: Ürün Kodu, Ürün adı, Ürün Birim, Malzeme Kod, Malzeme Ad, Malzeme Birim, Miktar, Birim€, TOPLAM€
- **Sheet3:** Ürün → toplam maliyet (özet)
  - Sütunlar: Ürün Kodu, Ürün Adı, Ürün Birim, Toplam Malzeme Maliyeti (€)

### Fatura Excel
- **Sheet1:** Faturalar (40K satır)
- **Sheet2:** Min-Max fiyatlar (8,190 ürün)

---

## PDF Teknik Çizim Görüntüleme

### Python venv
```
~/.hermes/pdf-venv/  (pymupdf yüklü)
```

### PDF → PNG Dönüştürme Komutu
```bash
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
doc = pymupdf.open('/path/to/ürün.pdf')
page = doc[0]
pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
pix.save('/tmp/çizim.png')
doc.close()
"
```

### Çizimi Görüntüleme Adımları
1. PDF dosyasını klasör yapısından bul (stok kodu + ".pdf")
2. pymupdf ile PNG'ye dönüştür
3. `/tmp/` konumuna kaydet
4. Windows yoluna kopyala: `/mnt/c/Users/mrtcr/Documents/HERMES/_temp_*.png`
5. Kullanıcıya Windows dosya yolunu ver

### PDF Bulma Algoritması
```python
import os
def find_product_pdf(base_path, product_code):
    """Ürün kodundan PDF çizimini bul"""
    for root, dirs, files in os.walk(base_path):
        if product_code + '.pdf' in files:
            return os.path.join(root, product_code + '.pdf')
        # Alternatif: MONTAJ ŞEMASI
        for f in files:
            if product_code in f and 'MONTAJ' in f.upper() and f.endswith('.pdf'):
                return os.path.join(root, f)
    return None
```

---

## JPK Ürün Fotoğrafları

**Normal ürün fotoğrafı istendiğinde:**
```
https://jpk.com.tr/{ürün-kodu}.jpg
```

Örnek: M02 SWSD KA 35 A1 WP için → `https://jpk.com.tr/M02SWSDKAKA35A1WP.jpg`

---

## Ürün Sorgulama Şablonu

```
## Ürün Sorgu Sonucu: [Ürün Kodu]

### Ürün Bilgisi
- Kod: [Kod]
- Adı: [Ad]
- Birim: [Birim]

### BOM Ağacı ([n] bileşen)
| # | Malzeme Kodu | Malzeme Adı | Miktar | Birim€ | Toplam€ |
|---|-------------|-------------|--------|--------|---------|

### PDF Çizimi
[Windows dosya yolu]

### JPK Fotoğraf
[JPK URL]

### Toplam Maliyet: €[tutar]
```

---

## Örnek: M02 SWSD KA 35 A1 WP

**Ürün Bilgisi:**
- Kod: M02 SWSD KA 35 A1 WP
- Adı: SWING 35W A1/20x40 KUTU PRF.AYK/ALT+YAY R9005/ ÜST ÇERÇEVE ELOKSALLİ
- Toplam Maliyet: €37.78

**PDF Konumu:**
```
/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/M02 Kaldırım Panoları/M02 SWSD KA 35 A1 WP/M02 SWSD KA 35 A1 WP.pdf
```

**BOM Ağacı:** 24 bileşen (Sheet1'den)

**JPK URL:** `https://jpk.com.tr/M02SWSDKAKA35A1WP.jpg`

---

## Hata Modları

- Excel dosyası bulunamazsa → dosya yolunu kontrol et
- BOM'da ürün yok → "Bu ürün BOM'da bulunamadı" mesajı ver
- PDF yok → montaj şeması PDF'ini ara (*MONTAJ ŞEMASI.pdf)
- Görüntü dönüştürme hatası → pymupdf venv'in çalıştığından emin ol
