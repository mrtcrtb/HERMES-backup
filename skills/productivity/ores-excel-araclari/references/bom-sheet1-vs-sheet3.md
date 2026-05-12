# BOM Excel - Sheet1 vs Sheet3 Yapısı

## Sheet Yapısı

| Sheet | İçerik | Kullanım |
|-------|--------|----------|
| Sheet1 | Ürün → alt bileşen (detaylı ağaç) | Ürün ağacı, tüm bileşenler |
| Sheet3 | Ürün → toplam maliyet (özet) | Maliyet sorgulama, fiyat karşılaştırma |

## Sheet1 Satır Yapısı

```
['Ürün Kodu', 'Ürün adı', 'Ürün Birim', 'Kullanılan Malzeme/ürün Kod', 
 'Kullanılan Malzeme/ürün Adı', 'Malzeme Birim', 'Miktar', 'Birim€', 'TOPLAM€']
```

## Sheet3 Satır Yapısı

```
['Ürün Kodu', 'Ürün Adı', 'Ürün Birim', 'Toplam Malzeme Maliyeti (€)']
```

## Arama Sırası

1. **Ürün özeti için:** Sheet3'te `row[0] == ürün_kodu` ile ara
2. **BOM ağacı için:** Sheet1'de `row[0] == ürün_kodu` ile tüm satırları bul

## Örnek: M02 SWSD KA 35 A1 WP

**Sheet3 Sonucu:**
```
['M02 SWSD KA 35 A1 WP', 'SWING 35W A1/20x40 KUTU PRF.AYK/ALT+YAY R9005/ ÜST ÇERÇEVE ELOKSALLİ', 'Adet', '37.777930434782611']
```

**Sheet1 BOM Ağacı (24 bileşen):**
| # | Malzeme Kodu | Malzeme Adı | Miktar | Birim€ |
|---|--------------|-------------|--------|--------|
| 1 | H10 06 A1 01121 9005 | U LAMA ÇERÇEVE ÖZEL A1 RAL 9005 SİYAH | 1 | 2.5638 |
| 2 | H10 92 SWSD KA 35 A1 HAM | KARKAS AYAK 20x40 KUTU PRF. | 1 | 2.9301 |
| 3 | H30 10 013 | BANT EPDM 13mm-K:2mm 25MT PE BANT SİYAH | 0.4 | 2.4981 |
| 4 | H06 41 001 810 KTF | YAY SWING CEKME KISA 8x10 SARIM | 2 | 1.6247 |
| 5 | H06 41 004 SY | SWING YAY AGZI KAPAMA PLASTİK SİYAH (M12) | 4 | 0.3850 |
| 6 | H07 39 005 | TAPA KUTU PROFİL 20x40 DIŞTAN GEÇME SİYAH | 4 | 0.0563 |
| 7 | H50 01 12 SWSD KA A1 S | SEPARATÖR DÜZ SWING 20x40 AYAKLI A1 | 1 | 0.2484 |
| 8 | H50 01 12 SWSD KA A1 U | KUTU SWING 20x40 AYAKLI A1 ÜST KUTU | 1 | 0.6574 |
| 9 | H50 10 01 A1 | POSET TORBA A1 70x100 cm | 2 | 0.1127 |
| 10 | H39 SWSD KA R35 | MONTAJ SET SWSD KA + SWSD R35 | 1 | 0.6950 |
| 11 | H50 00 ZFOLD 150110 | KARTON LEVHA Z FOLD 1500x1000mm | 2 | 0.5823 |
| 12 | H50 01 12 SWSD KA A1 A | KUTU SWING 20x40 AYAKLI A1 ALT KUTU | 1 | 0.6386 |
| 13 | H06 20 SW1 | KULAK 60x38,2x4 mm SAC LAZER HAM | 4 | 0.2442 |
| 14 | H01 11 35 6100 MEV1 | ÜST KAPAK 35 LİK 6100mm/MAT ELOKSAL | 6.4 | 0.7607 |
| 15 | H02 00 05 0 5 900130 M/P | PET UV ISI DAYANIMLI 0.5mm/900x1300mm | 1 | 2.3854 |
| 16 | H02 15 280 15603050 GR0 | PP OLUKLU S-LİNE 2.8mm 1560x3050mm | 0.2 | 8.7339 |
| 17 | F01 92 SWSD KA A1 | TOZ BOYAMA İŞÇ./KARKAS 20x40 KUTU | 1 | 6.0950 |
| 18 | H01 04 W35 6150 PRES | ALT PROFİL 35 LİK SU DEPOLU SWING ÇİFT TARAFLI | 3.2 | 1.7656 |
| 19 | H05 22 002 M12 ZNN | RONDELA TIRTILLI M12/ÇİNKO BEYAZ | 2 | 0.0108 |
| 20 | H06 01 25 V GLV | KÖŞEBENT 25 LİK (VİDALI)/GLV KAPLAMALI | 8 | 0.0751 |
| 21 | H06 04 35-38 | YAY (AD) 35-38 lik 32,3 x 38 mm | 20 | 0.0094 |
| 22 | H05 11 AKB M12x25 ZNN | CİVATA AKB M12x25/ÇİNKO BEYAZ | 2 | 0.0108 |
| 23 | H05 11 YHB M5x25 ZNN | CİVATA YHB M5x25/ÇİNKO BEYAZ | 4 | 0.0108 |
| 24 | H05 21 001 M5 ZNN | SOMUN STANDART M5/ÇİNKO BEYAZ | 4 | 0.0108 |

**Toplam:** €37.78 (Sheet3 ile uyumlu)
