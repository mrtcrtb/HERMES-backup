---
name: ores-display
description: ORES Display ürün maliyeti sorgulama, BOM analizi, OresQuote fiyat hesaplama, CBAM hesaplaması ve teknik bilgi için skill. Murti için özelleştirilmiş. Ayrıca bkz. teknik-malzeme-rehberi.md — malzeme seçimi ve imalat teknikleri.
author: Murti
version: 3.0
license: MIT
metadata:
  domain: ores-display
  language: tr
---

# ORES Display Skill v3

## Önemli: Fiyat Kaynağı Kuralları

⚠️ **Notion'daki fiyatlar ESKİ — asla fiyat bazı olarak kullanma!**
⚠️ **Katalog fiyatlarını Notion'dan alma — HERMES klasöründeki güncel dosyaları kullan!**

### Fiyat Kaynakları (Güvenilirlik Sırası)
1. **BOM Excel** → Sheet3 (ürün maliyeti)
2. **HERMES katalog dosyaları** → oresquote-motor pricing JSON'ları
3. **OresQuote hesabı** → Motor kodları ile hesapla
4. **Fatura Excel** → Sheet2 (min-max aralığı)

### Notion Kullanımı
✅ **Notion'dan al:** Teknik özellikler, boyutlar, malzeme detayları, montaj bilgisi
❌ **Notion'dan alma:** Fiyatlar, çarpanlar, maliyet hesaplamaları

---

## Ne Zaman Kullanılır

Bu skill şu konularda kullanılır:
- ORES ürün maliyeti sorgulama (BOM Excel'den)
- Fatura fiyat aralığı sorgulama (min-max)
- OresQuote motorları ile fiyat hesaplama
- Standart ebat karşılaştırması
- CBAM (Karbon Ayak İzi) hesaplamaları
- **Müşteri teknik soruları** → oresdisplay.com + Notion teknik bilgi

## Aktivasyon Kriterileri

Şu kelimelerden biri geçtiğinde bu skill'i yükle:
- "maliyet", "fiyat", "BOM", "CBAM", "ores", "display", "standart ebat"
- "OresQuote", "çizim oku", "fatura", "katalog", "tekstilbot", "framebot", "llbs", "magnet", "apano"
- "teknik özellik", "malzeme", "montaj", "kurulum", "boyut", "ağırlık"
- "PDF çizim", "teknik çizim", "stok kodu çizim", "ürün ağacı"

---

## Temel Bilgiler

### Dosya Yolları

```
Work Directory: C:\Users\mrtcr\Documents\HERMES
Fatura Excel: C:\Users\mrtcr\Documents\HERMES\ores\2022-2026 Ürün Fatura listesi.xlsx
BOM Excel: C:\Users\mrtcr\Documents\HERMES\ores\Karbon Ayak izi\Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx
OresQuote Motorları: C:\Users\mrtcr\Documents\HERMES\fiyat-listesi\oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/lib/
Web: https://oresdisplay.com
```

### Excel Yapıları

**Fatura Excel:**
- Sheet1=fatura: Ürün Kodu/Adı, Müşteri Kodu/Adı, Tarih, Birim, Miktar, Birim€, Toplam€ (40K satır)
- Sheet2=ürün min-max fiyat: 8,190 satır

**BOM Excel:**
- Sheet1=BOM detay
- Sheet2=malzeme fiyatları
- Sheet3=ürün özetleri (16,637 ürün → Toplam Maliyet)

---

## OresQuote Motorları — Detaylı Kullanım

### Motor Dosyaları ve Giriş Tipleri

| Motor | Dosya | Giriş Tipi | Çıkış Alanı |
|-------|-------|------------|-------------|
| tekstilbot | `lib/tekstilbot.ts` | `QuoteInput` | `hamMaliyet` |
| framebot | `lib/framebot.ts` | `FramebotInput` | `rawTotal` |
| llbs | `lib/llbs.ts` | `LlbsInput` | `rawTotal` |
| magnet | `lib/magnet.ts` | `MagnetInput` | `hamMaliyet` |
| apano | `lib/apano.ts` | `APanoInput` + `FramebotData` | `hamMaliyet` |

### Kaskad Tabanı

| Motor Grubu | Taban | Açıklama |
|-------------|-------|----------|
| tekstilbot | `hamMaliyet` | Fire sonrası toplam maliyet |
| magnet | `hamMaliyet` | Fire sonrası toplam maliyet |
| apano | `hamMaliyet` | Fire sonrası toplam maliyet |
| framebot | `rawTotal` | Fire/harcama düşülmeden önceki ham toplam |
| llbs | `rawTotal` | Fire/harcama düşülmeden önceki ham toplam |

### Çarpanlar

| Kullanım | Çarpan | Kaskad Parametreleri |
|----------|--------|----------------------|
| Katalog fiyatı | ×1.5991 | f%3 / GG%8 / K%25 |
| OresQuote satış | ×1.9734 | f%4-5 / GG%10 / K%50 |

---

## Müşteri Teknik Soruları — Cevap Kaynakları

### oresdisplay.com Ürün Sayfaları

Ürün teknik bilgisi için web sitesinden araştır:
- **URL format:** `https://oresdisplay.com/product/[urun-slug]/`
- **Sayfa içi tab'lar:** DESCRIPTION | PRODUCT INFO | ASSEMBLY INSTRUCTIONS | GRAPHIC SPECIFICATION

### Örnek: Textile Frame "FF17" (oresdisplay.com)

**Teknik Özellikler:**
- 17mm derinlik, gümüş eloksal alüminyum profil (E6/EV1)
- Tek taraflı sunum
- Duvar montajı için uygun
- Tavan askısı: paslanmaz çelik tel (siparişte belirtilecek)
- Özel ebatlar mevcut
- UV digital baskı ve sublimasyon baskıya uygun
- Baskı hizmeti sunuluyor

### Notion Kullanımı (Teknik Bilgi)

Notion sayfalarında şu bölümler teknik bilgi için kullanılabilir:
- Ürün teknik çizimleri
- Montaj talimatları
- Malzeme özellikleri
- Standart ebatlar

---

## Müşteriye Teknik Cevap Örneği

**Soru:** "FF17 textile frame kaç mm derinlik? Duvar montajı nasıl yapılır?"

**Cevap:**
```
FF17 Textile Frame Teknik Bilgiler:
• Derinlik: 17mm
• Profil: E6/EV1 anodize alüminyum (gümüş)
• Montaj: Duvar yüzeyine montaj (vida + dübel)
• Askı: İsteğe bağlı tavan askısı (paslanmaz çelik tel)
• Baskı: UV digital ve sublimasyon baskıya uygun
• Max ebat: Özel üretim mevcut

Montaj: Duvar tipine göre uygun dübel + vida kullanılır.
Detaylı montaj için ürüne ait kurulum kılavuzunu inceleyin.
```

---

## Standart Ebatlar

### A-Pano Standart Ebatları
| Kod | Ölçü (mm) |
|-----|-----------|
| B2  | 500×700   |
| A1  | 594×841   |
| B1  | 700×1000  |
| A0  | 841×1189  |
| B0  | 1000×1400 |

### Framebot / LLBS Standart Ebatları
| Kod | Ölçü (mm) |
|-----|-----------|
| A5  | 148×210   |
| A4  | 210×297   |
| A3  | 297×420   |
| A2  | 420×594   |
| A1  | 594×841   |
| A0  | 841×1189  |
| B3  | 350×500   |
| B2  | 500×700   |
| B1  | 700×1000  |
| B0  | 1000×1400 |

---

## Fiyat Sorgulama Sırası

1. **BOM maliyeti** → Sheet3'ten "Ürün Kodu" ile ara → "Toplam Maliyet" sütunu
2. **Katalog fiyatı** → EXW / Discounted / Standard (3'ünü de göster)
3. **OresQuote bot hesabı** → Motor dosyalarından hesapla (varsa)
4. **Fatura fiyat aralığı** → min - max

---

## Çizim Okuma Workflow

1. DXF → PDF (pdfplumber + mupdf)
2. PDF → PNG/JPG (Pillow preprocessing)

## Çıktı Formatı

Sorgu sonuçlarını şu formatta döndür:

```
## Ürün Sorgu Sonucu: [Ürün Kodu]

### BOM Maliyeti
| Kalem | Değer |
|-------|-------|
| Toplam Maliyet | ₺XXX |

### Katalog Fiyatları
| Tip | Fiyat |
|-----|-------|
| EXW | ₺XXX |
| Discounted | ₺XXX |
| Standard | ₺XXX |

### OresQuote Hesabı
[Varsa motor sonucu]

### Fatura Fiyat Aralığı
Min: ₺XXX | Max: ₺XXX
```

## Hata Modları

- Excel dosyası bulunamazsa → kullanıcıya dosya yolunu kontrol etmesini söyle
- BOM'da ürün yok → "Bu ürün BOM'da bulunamadı" mesajı ver
- Geçersiz ebat → en yakın 2 standart ebatı öner
- Motor uyumsuzluğu → hangi motorun uygun olduğunu belirt
- Teknik soru → oresdisplay.com veya Notion'dan araştır

---

## PDF Teknik Çizim ve Ürün Ağacı Bulma

### Dosya Konumu
ORES teknik çizimleri (SolidWorks .SLDDRW, .SLDASM ve PDF):
```
/mnt/c/Users/mrtcr/Documents/HERMES/ores/1KATALOG ÜRÜNLERİ2/
```

### PDF Çizimi Bulma Algoritması

1. **Stok kodundan PDF ara:**
   - `{STOK_KODU}.pdf` olarak doğrudan ara
   - Aynı klasörde `.SLDDRW` dosyası varsa yanında PDF de var

2. **Klasör yapısı örneği:**
   ```
   /M02 Kaldırım Panoları/M02 SWSD KA 35 A1 WP/
   ├── M02 SWSD KA 35 A1 WP.SLDASM      (montaj dosyası)
   ├── M02 SWSD KA 35 A1 WP.SLDDRW      (teknik çizim)
   ├── M02 SWSD KA 35 A1 WP.pdf         (PDF çıktı)
   └── M02 SWSD KA 35 A1 WP MONTAJ ŞEMASI.pdf
   ```

3. **BOM ağacı Sheet1'den bulunur:**
   - Sheet1: Ürün → alt bileşen (detaylı ağaç)
   - Sheet3: Ürün → toplam maliyet (özet)

### PDF Çizimi Bulma ve Görüntüleme

**Python venv:** `~/.hermes/pdf-venv/` (pymupdf yüklü)

```bash
# PDF'i PNG'ye dönüştür
~/.hermes/pdf-venv/bin/python3 -c "
import pymupdf
doc = pymupdf.open('ürün.pdf')
page = doc[0]
pix = page.get_pixmap(matrix=pymupdf.Matrix(1.5, 1.5))
pix.save('/tmp/çizim.png')
doc.close()
"
```

**Çizimi göstermek için:**
1. `/tmp/çizim.png` dosyasını Windows yoluna kopyala
2. Kullanıcıya dosya yolunu ver

---

### JPK Ürün Fotoğrafları

**Normal ürün fotoğrafı istendiğinde JPK URL kullan:**
```
https://jpk.com.tr/ürün-kodu.jpg
```

Veya oresdisplay.com'dan ürün sayfasını kontrol et.

---

### Örnek: M02 SWSD KA 35 A1 WP

**Ürün Bilgisi:**
- Kod: M02 SWSD KA 35 A1 WP
- Adı: SWING 35W A1/20x40 KUTU PRF.AYK/ALT+YAY R9005/ ÜST ÇERÇEVE ELOKSALLİ
- Toplam Maliyet: €37.78

**BOM Ağacı (24 bileşen):**
| # | Malzeme Kodu | Malzeme Adı | Miktar | Birim€ |
|---|--------------|-------------|--------|--------|
| 1 | H10 06 A1 01121 9005 | U LAMA ÇERÇEVE ÖZEL A1 RAL 9005 SİYAH | 1 | 2.5638 |
| 2 | H10 92 SWSD KA 35 A1 HAM | KARKAS AYAK 20x40 KUTU PRF.SWSD KA 35 A1 HAM | 1 | 2.9301 |
| 3 | H30 10 013 | BANT EPDM 13mm-K:2mm 25MT PE BANT SİYAH | 0.4 | 2.4981 |
| 4 | H06 41 001 810 KTF | YAY SWING CEKME KISA 8x10 SARIM | 2 | 1.6247 |
| ... | ... | ... | ... | ... |

### Kullanım Senaryosu

**Kullanıcı:** "M02 SWSD KA 35 A1 WP'nin teknik çizimini ve BOM'unu göster"

**Yapılacaklar:**
1. BOM Excel Sheet3'ten ürün bilgisi + toplam maliyet al
2. BOM Excel Sheet1'den alt bileşenleri listele
3. PDF çizimi dosya sisteminden bul
4. Tümünü kullanıcıya sun

### Dosya Aramak İçin
```python
import os
def find_product_pdf(base_path, product_code):
    """Ürün kodundan PDF çizimini bul"""
    for root, dirs, files in os.walk(base_path):
        if product_code + '.pdf' in files:
            return os.path.join(root, product_code + '.pdf')
    return None
```