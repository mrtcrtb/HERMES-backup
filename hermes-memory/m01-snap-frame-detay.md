# M01 Snap Frame — Detaylı İnceleme

> Tarih: 2026-05-10
> Kaynak: BOM Excel (Sheet1: 3,222 ürün)
> Ürün: PFSS, PFRS, Euro, Instagram ve diğer Snap Frame tipleri

---

## 1. M01 ÜRÜN AİLESİ GENEL BAKIŞ

**Toplam Ürün:** 3,222 çeşit

### Alt Kategoriler

| Kod | Açıklama | Ürün Sayısı |
|-----|----------|-------------|
| PFSS | Profile Frame Snap (Gönye köşe) | 2,079 |
| PFRS | Profile Frame Rondo (Yuvarlak köşe) | 338 |
| EURO | Euro çerçeve (Instagram vb.) | 147 |
| INSTAGRAM | Instagram çerçeve serisi | 4 |
| CONVEX | Convex özel çerçeve | 1 |
| Diğer | Özel ürünler | 653 |

---

## 2. PFSS — SNAP FRAME GÖNYE (Ana Ürün)

### 2.1 PFSS Kodlama Mantığı

```
M01 PFSS [KALINLIK] [EBAT] [ÖN KORUMA] [RENK] [EK]
```

**Örnekler:**
```
M01 PFSS 25 050070 TKx R9005
     ↓    ↓   ↓       ↓   ↓
  Kod Kalınlık Ebat  ÖK   Renk

M01 PFSS 32 060084 TKx R9005
     ↓    ↓   ↓       ↓   ↓
  Kod Kalınlık Ebat  ÖK   Renk
```

### 2.2 Kalınlık Seçenekleri

| Kalınlık | Kullanım | Profil Tipi |
|----------|----------|-------------|
| 20mm | İnce, A6-A5 | Havalı |
| 25mm | Standart | Orta sınıf |
| 32mm | Güçlendirilmiş | A1-B1 |
| 45mm | Ağır | Büyük boyut |

### 2.3 Standart Ebatlar

| Kod | mm (G×Y) | Açıklama |
|-----|-----------|----------|
| 011015 | 105×148 | A6 |
| 015021 | 148×210 | A5 |
| 021030 | 210×297 | A4 |
| 030042 | 297×420 | A3 |
| 042060 | 420×600 | A2 |
| 050070 | 500×700 | B2 |
| 060084 | 594×841 | A1 |
| 070100 | 700×1000 | B1 |

### 2.4 Ön Koruma Kodları

| Kod | Malzeme | Kalınlık | Kullanım |
|-----|---------|----------|----------|
| TKx | PVC/PET | 0.45mm | Standart (Tekli) |
| TK | PVC/PET | 0.45mm | Standart |
| CPx | PVC/PET | 0.45mm | Çoklu paket |
| VKF | PVC | - | Vakıflı |
| NONE | Yok | - | Arkalıkta cam |
| AC | Akrilik | 1.5mm | Premium |

### 2.5 Renk Kodları

| Kod | Renk | Boya Tipi |
|-----|------|-----------|
| R9005 | Siyah | Toz boya |
| R9006 | Gri | Texture |
| R3020 | Kırmızı | Toz boya |
| ELOX | Eloksal | Doğal |
| CRM | Krom | Kaplama |
| HAM | Ham | Boyasız |

---

## 3. BOM MALZEME DETAYLARI

### 3.1 PFSS 25 B2 TKx R9005 — Standart BOM

**Ürün:** `M01 PFSS 25 050070 TKx R9005`
**Açıklama:** ÇERÇEVE GÖNYE T.T 25 lik B2 TEKLİ PK/RAL9005

**Malzeme Listesi:**

| # | Malzeme Kod | Malzeme Adı | Miktar | Birim € | Toplam € | Kategori |
|---|-------------|-------------|--------|---------|----------|----------|
| 1 | H39 004 | MONTAJ SET 4 LÜ DÜBEL+VİDA | 1 | 0.066 | 0.07€ | MONTAJ |
| 2 | H06 04 25Y | YAY (AD) 25 lik | 16 | 0.011 | 0.17€ | YAY |
| 3 | H50 01 01 B2 | KUTU TEKLİ 25 lik CERCEVE B2 | 1 | 0.479 | 0.48€ | PAKET |
| 4 | H50 10 01 B2 | POSET TORBA B2 65x85cm | 1 | 0.094 | 0.09€ | PAKET |
| 5 | H50 04 25 T10 B2 | KOLİ 25 likB2 10lu | 0.1 | 0.808 | 0.08€ | PAKET |
| 6 | H01 11 25 6100 R9005 | ÜST KAPAK 25 LİK/RAL9005 | 2.7m | 0.517 | 1.40€ | PROFIL |
| 7 | H01 01 25 6100 PRES | ALT PROFİL 25 lik PRES | 2.65m | 0.582 | 1.54€ | PROFIL |
| 8 | H02 00 00 0 45 B2 M/P | PVC-PET 0.45mm/B2 | 1 | 0.488 | 0.49€ | ÖN KORUMA |
| 9 | H06 01 25 V GLV | KÖŞEBENT 25 LİK VİDALI/GLV | 4 | 0.075 | 0.30€ | BAGLANTI |
| 10 | H02 10 01 1 10601500 | Polistren Gri 1mm | 0.25 | 3.428 | 0.86€ | ARKALIK |

---

### 3.2 PFSS 32 A1 TKx R9005 — Standart BOM

**Ürün:** `M01 PFSS 32 060084 TKx R9005`
**Açıklama:** ÇERÇEVE GÖNYE T.T 32 lik A1 TEKLİ PK/RAL9005

**Malzeme Listesi:**

| # | Malzeme Kod | Malzeme Adı | Miktar | Birim € | Toplam € | Kategori |
|---|-------------|-------------|--------|---------|----------|----------|
| 1 | H01 11 32 6100 R9005 | ÜST KAPAK 32 LİK/RAL9005 | 3.26m | 0.995 | 3.25€ | PROFIL |
| 2 | H01 01 32 6100 PRES | ALT PROFİL 32 LİK PRES | 3.18m | 0.845 | 2.69€ | PROFIL |
| 3 | H02 00 00 0 5 A1 M/P | PVC-PET 0.5mm/A1 | 1 | 0.967 | 0.97€ | ÖN KORUMA |
| 4 | H50 01 01 A1 32 | KUTU TEKLİ 32 lik CERCEVE A1 | 1 | 0.600 | 0.60€ | PAKET |
| 5 | H50 04 32 T10 A1 | KOLİ 32 likA1 10lu | 0.1 | 1.503 | 0.15€ | PAKET |
| 6 | H50 10 01 A1 | POSET TORBA A1 70x100cm | 1 | 0.113 | 0.11€ | PAKET |
| 7 | H39 004 | MONTAJ SET 4 LÜ | 1 | 0.066 | 0.07€ | MONTAJ |
| 8 | H02 10 01 1 9601260 | Polistren Gri 1mm | 0.5 | 2.376 | 1.19€ | ARKALIK |
| 9 | H06 01 32 V GLV | KÖŞEBENT 32 LİK VİDALI/GLV | 4 | 0.103 | 0.41€ | BAGLANTI |
| 10 | H06 04 32 | YAY (AD) 32 lik | 14 | 0.009 | 0.13€ | YAY |

---

### 3.3 PFRS 25 B2 TKx — Rondo Varyantı

**Ürün:** `M01 PFRS 25 050070 TKx`
**Açıklama:** ÇERÇEVE RONDO T.T 25 lik B2 TEKLİ PK

**Fark: Köşebent yerine Rondo Köşe Takımı**

| # | Malzeme Kod | Malzeme Adı | Miktar | Birim € | Toplam € | Kategori |
|---|-------------|-------------|--------|---------|----------|----------|
| 1 | H50 01 01 B2 | KUTU TEKLİ 25 lik CERCEVE B2 | 1 | 0.479 | 0.48€ | PAKET |
| 2 | H07 09 25 CRM | 25 LİK RONDO KÖŞE HAZIR TAKIMI | 4 | 0.216 | 0.86€ | KÖŞE |
| 3 | H02 00 00 0 45 B2 M/P | PVC-PET 0.45mm/B2 | 1 | 0.488 | 0.49€ | ÖN KORUMA |
| 4 | H01 11 25 6100 MEV1 | ÜST KAPAK 25 LİK/MAT ELOKSAL | 2.6m | 0.695 | 1.81€ | PROFIL |
| 5 | H01 01 25 6100 PRES | ALT PROFİL 25 lik PRES | 2.45m | 0.582 | 1.43€ | PROFIL |

---

## 4. MALZEME KATEGORİLERİ

### 4.1 PROFIL GRUBU

| Malzeme | Fonksiyon | 25mm (B2) | 32mm (A1) |
|---------|-----------|-----------|-----------|
| ÜST KAPAK | Üst kenar koruması | 2.7m × 0.52€ | 3.26m × 1.00€ |
| ALT PROFİL | Alt profil + snap | 2.65m × 0.58€ | 3.18m × 0.85€ |

**Üst Kapak Seçenekleri:**
- **PRES**: Preseli (standart snap)
- **MEV1**: Mat eloksallı
- **RALxxxx**: Toz boyalı

**Alt Profil Tipleri:**
- **PRES**: Preseli (snap mekanizması)
- **TIRNAKSIZ**: Vida ile sabit

### 4.2 YAY SİSTEMİ

| Kalınlık | Yay Tipi | Adet (B2) | Adet (A1) | Birim Fiyat |
|----------|----------|-----------|-----------|-------------|
| 20mm | H06 04 20Y | 12 | - | 0.011€ |
| 25mm | H06 04 25Y | 16 | - | 0.011€ |
| 32mm | H06 04 32 | - | 14 | 0.009€ |
| 45mm | H06 04 45 | - | 12 | 0.012€ |

**Yay Hesabı:** (En + Boy) × 2 / Yay aralığı

### 4.3 ÖN KORUMA

| Malzeme | Kalınlık | m² Fiyat (B2) | m² Fiyat (A1) |
|---------|----------|---------------|----------------|
| PVC-PET | 0.45mm | 0.49€ | - |
| PVC-PET | 0.5mm | - | 0.97€ |
| PET UV | 0.5mm | 0.75€ | 1.20€ |

### 4.4 ARKALIK

| Malzeme | Kalınlık | Kullanım |
|---------|----------|----------|
| Polistren Gri | 1mm | Standart arkalık |
| Polistren Beyaz | 1mm | Beyaz yüzey |
| FOREX | 3mm | Güçlendirilmiş |

### 4.5 KÖŞE BİRLEŞTİRME

#### PFSS — Gönye (Kare) Köşe
| Malzeme | Açıklama | Birim Fiyat |
|---------|----------|-------------|
| H06 01 25 V GLV | Köşebent 25 LİK VİDALI/GLV | 0.075€ |
| H06 01 32 V GLV | Köşebent 32 LİK VİDALI/GLV | 0.103€ |

#### PFRS — Rondo (Yuvarlak) Köşe
| Malzeme | Açıklama | Birim Fiyat |
|---------|----------|-------------|
| H07 09 25 CRM | 25 LİK RONDO KÖŞE HAZIR TAKIMI KROM | 0.216€ |
| H07 09 32 CRM | 32 LİK RONDO KÖŞE HAZIR TAKIMI KROM | 0.288€ |

---

## 5. SNAP FRAME MONTAJ

### 5.1 Profil Kesimi

```
B2 (500×700mm) için:
- Üst kapak: 500 + 500 + 25 + 25 = 1050mm (kayıp payı)
- Alt profil: 500 + 500 + 25 + 25 = 1050mm
- Yan profiller: 700 + 700 = 1400mm

Toplam profil: 2.7m + 2.65m = 5.35m
```

### 5.2 Yay Montajı

```
1. Alt profile yayları tak
2. Üst kapağı profile geçir
3. Köşebentlerle birleştir
4. Snap mekanizmasını test et
```

### 5.3 Snap Mekanizması

```
    ┌─────────────────────────┐
    │    ÜST KAPAK (Tırnağlı)│
    ├─────────────────────────┤
    │                         │
    │  ┌─────────────────┐   │
    │  │  ÖN KORUMA      │   │
    │  └─────────────────┘   │
    │         ↑              │
    │    [YAY] basınç        │
    │         ↓              │
    │  ┌─────────────────┐   │
    │  │  ALT PROFİL     │   │
    │  │  (Snap kanalı)  │   │
    │  └─────────────────┘   │
    └─────────────────────────┘
```

---

## 6. PAKETLEME

### 6.1 Kutu İçeriği

**PFSS 25 B2 — 1 Adet:**
```
1× ÜST KAPAK 25 LİK (karton tube)
1× ALT PROFİL 25 LİK (karton spiral)
1× MONTAJ SETİ (poşet)
1× YAY SETİ (poşet)
1× KÖŞEBENT (poşet)
1× ÖN KORUMA (poşet veya palet)
```

### 6.2 Ambalaj Maliyeti

| Kalem | Birim Fiyat |
|-------|-------------|
| KUTU (Mikro Dopel) | 0.48€ |
| POSET TORBA | 0.09€ |
| KOLİ (10'lu) | 0.08€ |

---

## 7. VARYANTLAR

### 7.1 WP (WaterProof) — Su Geçirmez

```
M01 PFSS 25 050070 TKx WP
```

**Ek Malzemeler:**
| Malzeme | Miktar | Birim € | Toplam |
|---------|--------|---------|--------|
| BANT EPDM 9mm 10mt | 0.25 | 0.69€ | 0.17€ |
| PET UV 0.5mm | 0.25 | 3.01€ | 0.75€ |

### 7.2 DAP (Dinamik Aparat) — Askılı

```
M01 PFRS 25 050070 TKx DAP
```

**Ek Malzemeler:**
| Malzeme | Miktar | Birim € | Toplam |
|---------|--------|---------|--------|
| KANALİÇİ APARAT DİNAMİK | 2 | 0.038€ | 0.08€ |
| KİLİTLİ TORBA | 1 | 0.009€ | 0.01€ |

### 7.3 +DLK (Delikli) — Duvar Montajlı

```
M01 PFSS 25 050070 TKx +DLK
```

**Ek Malzemeler:**
| Malzeme | Miktar | Birim € | Toplam |
|---------|--------|---------|--------|
| MONTAJ SET 4 LÜ | 1 | 0.066€ | 0.07€ |

---

## 8. STANDART EBATLAR VE MALİYET

### PFSS 25 TKx (Gönye, Tekli, Standart)

| Ebat | Kod | Profil (m) | Ön Koruma | Yay | Toplam € |
|------|-----|------------|-----------|-----|----------|
| A6 | 011015 | 1.0m | 0.15€ | 0.12€ | ~2.5€ |
| A5 | 015021 | 1.2m | 0.22€ | 0.13€ | ~3.0€ |
| A4 | 021030 | 1.6m | 0.35€ | 0.15€ | ~4.0€ |
| A3 | 030042 | 2.2m | 0.60€ | 0.16€ | ~5.5€ |
| B2 | 050070 | 3.4m | 0.49€ | 0.17€ | ~5.5€ |
| A1 | 060084 | 4.0m | 0.97€ | 0.18€ | ~8.0€ |
| B1 | 070100 | 4.6m | 1.40€ | 0.19€ | ~9.5€ |

### PFSS 32 TKx (Gönye, Tekli, Güçlendirilmiş)

| Ebat | Kod | Profil (m) | Ön Koruma | Yay | Toplam € |
|------|-----|------------|-----------|-----|----------|
| A3 | 030042 | 2.4m | 0.65€ | 0.14€ | ~6.5€ |
| B2 | 050070 | 3.5m | 0.75€ | 0.15€ | ~7.0€ |
| A1 | 060084 | 4.2m | 0.97€ | 0.13€ | ~9.0€ |
| B1 | 070100 | 4.8m | 1.50€ | 0.14€ | ~10.5€ |

---

## 9. PFSS vs PFRS KARŞILAŞTIRMASI

| Özellik | PFSS (Gönye) | PFRS (Rondo) |
|---------|---------------|---------------|
| Köşe | 90° kesim | Rondo profil |
| Görünüm | Keskin, modern | Yumuşak, klasik |
| Montaj | Köşebent + vida | Rondo takımı |
| Maliyet | ~0.30€ (köşebent) | ~0.86€ (rondo) |
| Güvenlik | Kesme riski var | Emniyetli kenar |

---

## 10. ÖZEL KODLAR

| Kod | Açıklama | Örnek |
|-----|----------|-------|
| TKx | Standart ön koruma | PVC 0.45mm |
| CPx | Çoklu paket | 10'lu ambalaj |
| VKF | Vakıflı | Özel form |
| WP | WaterProof | EPDM conta |
| DAP | Dinamik Aparat | Askı sistemi |
| +DLK | Delikli | Duvar montaj |
| Rxxxx | RAL renk | R9005, R3020 |
| ELOX | Eloksallı | Doğal gümüş |
| CRM | Krom kaplama | Dekoratif |

---

## 11. ÜRETİM AŞAMALARI

```
1. KESİM
   ├─ Üst kapak kesimi (2× en + 2× boy)
   ├─ Alt profil kesimi (2× en + 2× boy + kayıp)
   └─ Yan profiller kesimi (2× boy)

2. DELME/BÜKÜM
   ├─ Snap kanalı açma (alt profil)
   ├─ Tırnak bükümü (üst kapak)
   └─ Vida delikleri (köşebent)

3. YAY MONTAJI
   ├─ Yayları alt profile yerleştir
   └─ Yayları eşit aralıklı dağıt

4. BOYA (varsa)
   ├─ Toz boya uygulama
   └─ Kurutma fırını

5. ÖN KORUMA KESİM
   └─ PVC/PET kesimi (ebat +5mm pay)

6. BİRLEŞTİRME
   ├─ Alt profil + yaylar
   ├─ Üst kapak takma
   ├─ Yan profiller
   └─ Köşebent/vida ile sabitleme

7. KALİTE KONTROL
   ├─ Snap testi
   ├─ Ölçü kontrolü
   └─ Görsel kontrol

8. PAKETLEME
   ├─ Poset torba
   ├─ Kutu (mikro dopel)
   └─ Kolili sevkiyat
```

---

## 12. SORUN GİDERME

| Sorun | Sebep | Çözüm |
|-------|-------|-------|
| Grafik düşüyor | Yay kaybolmuş | Yay değiştir (H06 04 xxY) |
| Köşe açılıyor | Vida gevşemiş | Köşebent sıkılaştır |
| Kenar kesiyor | Tırnak fazla sivri | ELOX profilliğe geç |
| Su giriyor | Conta yok | EPDM bant ekle |
| Grafik kırışıyor | Ön koruma kalın değil | 0.5mm PET'e geç |

---

## 13. KOD OKUMA REHBERİ

```
M01 PFSS 32 060084 TKx R9005 04005
     ↓   ↓   ↓    ↓       ↓   ↓    ↓
   Kod Tip Kalınb. Ebat  ÖK   Renk Özel
                     ÖnKor       ProjeNo
```

**Parça Parça:**
| Parça | Anlam |
|-------|-------|
| M01 | Snap Frame ana kategori |
| PFSS | Profile Frame Snap Style (Gönye) |
| 32 | 32mm profil kalınlığı |
| 060084 | 594×841mm (A1 ebat) |
| TKx | PVC ön koruma (tekli) |
| R9005 | RAL9005 Siyah toz boya |
| 04005 | Özel delikli / Proje:04005 |

---

## 14. HIZLI MALİYET HESAPLAMA

### Formül:
```
Toplam = Profil(m) × BirimFiyat + OnKoruma + Yay + Montaj + Paket
```

### Örnek: PFSS 25 B2 TKx R9005
```
Profil:  (2.7 + 2.65)m × 0.55€  = 2.94€
ÖnKor:  1 × 0.49€                 = 0.49€
Yay:    16 × 0.011€               = 0.18€
Montaj: 1 × 0.07€                 = 0.07€
Paket:  1 × 0.57€                 = 0.57€
─────────────────────────────────
TOPLAM:                            = 4.25€
```

---

*Bu doküman M01 Snap Frame ürün ailesini anlamak için referanstır.*
