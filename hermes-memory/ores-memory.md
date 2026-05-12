---
name: orex-ores-memory
description: ORES Display için öğrenilen tüm bilgiler - maliyet, fiyat, BOM, CBAM, OresQuote motor detayları, teknik bilgi
type: domain_knowledge
---

# ORES Display Bilgi Bankası v3

## Önemli Kurallar

⚠️ **Notion fiyatları ESKI** — asla fiyat bazı olarak kullanma
⚠️ **Katalog fiyatlarını Notion'dan alma** — HERMES klasöründeki güncel dosyaları kullan

### Bilgi Kaynakları
| Soru Tipi | Kaynak |
|-----------|--------|
| Maliyet/fiyat | HERMES BOM Excel + OresQuote motorları |
| Teknik özellik | oresdisplay.com ürün sayfaları |
| Montaj/malzeme | oresdisplay.com + Notion |
| Standart ebatlar | Aşağıda bu dosyada |

---

## Temel Dosya Yolları

| Dosya | Yol |
|-------|-----|
| Work Directory | `C:\Users\mrtcr\Documents\HERMES` |
| Fatura Excel | `C:\Users\mrtcr\Documents\HERMES\ores\2022-2026 Ürün Fatura listesi.xlsx` |
| BOM Excel | `C:\Users\mrtcr\Documents\HERMES\ores\Karbon Ayak izi\Ores Ürün Bom Listeleri ve Malzeme fiyatları.xlsx` |
| OresQuote Motorları | `C:\Users\mrtcr\Documents\HERMES\fiyat-listesi\oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/lib/` |
| Web | `https://oresdisplay.com` |

## oresdisplay.com Kullanımı

Ürün teknik bilgisi için: `https://oresdisplay.com/product/[urun-slug]/`
Tab'lar: DESCRIPTION | PRODUCT INFO | ASSEMBLY INSTRUCTIONS | GRAPHIC SPECIFICATION

---

## OresQuote Motorları v1.19

### Motor Listesi

| Motor | Dosya | Çıktı Alanı | Kaskad Tabanı |
|-------|-------|-------------|---------------|
| tekstilbot | `src/lib/tekstilbot.ts` | `QuoteResult.salesPrice` | `hamMaliyet` |
| framebot | `src/lib/framebot.ts` | `FramebotResult.salesPrice` | `rawTotal` |
| llbs | `src/lib/llbs.ts` | `LlbsResult.salesPrice` | `rawTotal` |
| magnet | `src/lib/magnet.ts` | `MagnetResult.salesPrice` | `hamMaliyet` |
| apano | `src/lib/apano.ts` | `APanoResult.salesPrice` | `hamMaliyet` |

### Çarpanlar

| Kullanım | Çarpan | Fire | İşçilik | GenGider | Kar |
|----------|--------|------|---------|----------|-----|
| Katalog | ×1.5991 | 3% | 8% | 25% | — |
| OQ Satış | ×1.9734 | 4-5% | 10% | 50% | — |

---

## Standart Ebatlar

### A-Pano (Display standları)
| Kod | mm |
|-----|-----|
| B2 | 500×700 |
| A1 | 594×841 |
| B1 | 700×1000 |
| A0 | 841×1189 |
| B0 | 1000×1400 |

### Framebot / LLBS
| Kod | mm |
|-----|-----|
| A5 | 148×210 |
| A4 | 210×297 |
| A3 | 297×420 |
| A2 | 420×594 |
| A1 | 594×841 |
| A0 | 841×1189 |
| B3 | 350×500 |
| B2 | 500×700 |
| B1 | 700×1000 |
| B0 | 1000×1400 |

---

## Fiyat Sorgulama Sırası

1. **BOM maliyeti** → Sheet3 Ürün Kodu → Toplam Maliyet
2. **Katalog fiyatı** → EXW / Discounted / Standard
3. **OresQuote bot hesabı** → Motor dosyalarından
4. **Fatura fiyat aralığı** → min - max

---

## Çizim Okuma

1. DXF → PDF (pdfplumber + mupdf)
2. PDF → PNG/JPG (Pillow preprocessing)

## Notion İkinci Beyin

https://muuai.notion.site/Hermes-35b6a6a032a781a48e03d951cb87633d

---

## Teknik Malzeme Rehberi

/HERMES/hermes-memory/teknik-malzeme-rehberi.md — Alüminyum profiller (6063-T5, 25-160mm), LED sistemleri (yandan/zemin/akrilik LED, 18€/mt–2€/mt), arkalık malzemeleri (AL/GLV/PS/PSB/PP), ön koruma (PET/PET2K/PETG/AC1.5), boya faktörü (1.25€/m), lazer kaynak/TIG/MIG, dış mekan malzeme kuralları (WP/UV/PET2K), B1 yanmaz sertifika gereksinimleri, BOM hesaplama şablonları.