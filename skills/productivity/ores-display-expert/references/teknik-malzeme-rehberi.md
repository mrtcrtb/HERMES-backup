# ORES Display — Malzeme Teknik Rehberi
## BOM Maliyet Analizi ve Özel Ürün İmalatı İçin

> Kaynak: OresQuote motor kaynak kodları (tekstilbot, framebot, llbs, magnet, apano) + pricing JSON dosyaları
> Tarih: 2026-05-10

---

## 1. ALÜMİNYUM PROFİLLER

### 1.1 Alüminyum Ekstrüzyon Profiller — Display İmalatı

**Kullanım:** Tüm çerçeve (frame), lightbox ve mobil stand ürünlerinin iskeleti.

| Profil Tipi | Kalınlık | Kullanım Alanı | Teknik Özellik |
|-------------|----------|----------------|----------------|
| 25mm LED profil | 25mm | LLBS, Snap Frame, Magnet | Tek taraflı çerçeve, LED bar yuvalı |
| 30mm LED profil | 30mm | LLBS, Magnet | Daha güçlü LED bar适配 |
| 35mm LED profil | 35mm | Lightbox, stand çerçeve | Standart aydınlatmalı ürünler |
| 46mm LED profil | 46mm | Büyük lightbox | Uzun ömürlü LED bar, A0+/B0+ ebatsel |
| FF75 profil | 75mm | Tekstil stand | Yüksek çekme kuvveti, kumaş germe |
| FF95 profil | 95mm | Büyük tekstil stand | Galvaniz destek profili entegrasyonu |
| FF110 profil | 110mm | Endüstriyel tekstil | Ağır kumaş yükü |
| FF150/160 profil | 150-160mm | Dev perede | Maximum germe yüzeyi |

**Malzeme Özellikleri:**
- Alaşım: 6063-T5 (en yaygın, iyi extrüzyon + orta mukavemet)
- Sertlik: ~75 HB
- Yoğunluk: 2.70 g/cm³
- Eğilme mukavemeti: ~160 MPa
- Termal genleşme: 23.5 × 10⁻⁶ /°C

**Yüzey İşlemleri:**
- **Eloksal (Anodized):** Doğal gümüş/ gri. Elektrolitik işlemle Al₂O₃ tabakası. Sertlik ~400 HV. Korozyona karşı dayanıklı. İç mekan varsayılan.
- **Toz boya (Powder coating):** RAL kodlarıyla boyama. RAL9005 (siyah), RAL9003 (beyaz), RAL3020 (kırmızı), vs. Dış mekan için önerilir.
- **Krom kaplama (Chrome):** Dekoratif, ayna görünümü.
- **Altın eloksal (Gold anodized):** Dekoratif.

**Kesme ve İşleme:**
- Alüminyum profiller **45° gonyede kesilir** (çerçeve köşeleri için)
- İki tip köşe birleştirme:
  - **PFSS (Square/Snap):** 45° gonye kesim — snap frame, hızlı montaj
  - **PFRS (Rounded):** Yuvarlak köşe — dekoratif görünüm
- **Lazer kaynağı:** Alüminyum profil köşe birleştirmelerinde TIG/MIG kaynak kullanılır. Alternatif olarak **dış köşe birleştirme plakası (corner bracket)** + vida.

**Atık Oranı:**
- Profil kesiminde %3–8 fire (boya + kesim kayıpları)
- LLBS motorunda `wasteRate` parametresi: standart %3

---

## 2. LED SİSTEMLER

### 2.1 LED Modül Tipleri

| LED Tipi | €/mt | Kullanım | Teknik Özellik |
|----------|------|----------|----------------|
| LED modul (yandan) | 18.0 €/mt | Tekstil yandan LED | Şerit LED, profil içine entegre |
| LED modul (zemin) | 2.0 €/mt | Tekstil zemin LED | Düşük maliyet, az ışık |
| LED modul (akrilik) | 4.2 €/mt | Akrilik LED'li | Standart LED bar |
| LED modul (standart) | 4.2 €/mt | LLBS, Magnet | 4.2 €/mt standart |

**LED Bar Montaj:**
- Kısa kenar < 300mm → LED'ler kısa kenara monte (tek taraf)
- Kısa kenar ≥ 300mm → LED'ler uzun kenara monte (çift taraf, daha homojen ışık)
- **Işık şiddeti:** 2200–4200 LUX (ürüne göre değişir)
- **Renk sıcaklığı:** 3200K (sıcak) – 6500K (soğuk beyaz)
- **LED ömür:** ~50,000 saat

### 2.2 LED Aksesuar

| Aksesuar | Birim fiyat | Açıklama |
|----------|-------------|----------|
| Adaptör | 15.0 €/adet | LED güç kaynağı |
| Kablo seti (1 set) | 2.0–3.0 €/set | Bağlantı kablosu |
| Su geçirmez m başına | 0.80 €/mt | Dış mekan LED koruması |
| Amper adaptörü | Değişken | Led sayısına göre Watt hesabı |

---

## 3. ARKALIK VE ZEMİN MALZEMELERİ (Backing)

### 3.1 Arkalık Malzeme Kodları ve Kullanım

| Kod | Malzeme | Kalınlık | Kullanım | Özellik |
|-----|---------|----------|----------|---------|
| AL | Alüminyum ham | 1mm | İç mekan lightbox | Hafif, korozyona dayanıklı |
| EM | Emaye zemin | 0.5mm | Özel uygulama | İnce, dayanıklı yüzey |
| GLV | Galvaniz ham | Değişken | Dış mekan | Çinko kaplama, pas önleyici |
| GLVB | Galvaniz beyaz | — | Beyaz boyalı galvaniz | Pre-boyah, estetik |
| PS | Polistiren gri | — | İç mekan, hafif | Ekonomik, kırılgan |
| PSB | Polistiren beyaz | — | İç mekan | Beyaz yüzey, prezentabl |
| PP | PP oluklu | — | Geçici/taşınabilir | Hafif, geri dönüşümlü |

**Seçim Kriterleri:**
- İç mekan: AL, PS, PSB yeterli
- Dış mekan: GLV veya GLVB şart (korozyon önleme)
- Ağır ürün: AL (yüksek mukavemet/gravity)

### 3.2 Tekstil Arkalık Seçenekleri

| Kod | Malzeme | LED Varyantı | Kullanım |
|-----|---------|-------------|----------|
| `none` | Arkasız | yandan_led, pro | Işıksız veya yandan LED |
| `kms2` | Blackout kumaş | yandan_led, pro | Işık geçirmez, arka görünüm engelleme |
| `kom3` | Kompozit 3mm beyaz | Tümü | İç mekan, düz arkalık |
| `galvaniz` | Beyaz galvaniz | zemin_led, akrilik_led | Dış mekan zorunlu |

**Blackout kumaş (kms2):** Poliester bazlı, ışık geçirmezlik %100'e yakın.

---

## 4. ÖN KORUMA VE YÜZEY KORUMA (Front Protection)

### 4.1 Koruma Malzemeleri — İç/Dış Mekan Karşılaştırması

| Kod | Malzeme | Kalınlık | İç Mekan | Dış Mekan | UV Dayanımı |
|-----|---------|----------|----------|-----------|-------------|
| NONE | Korumasız | — | ✓ | ✗ | — |
| PET | Şeffaf PVC | 0.5mm | ✓ | ✗ | Zayıf |
| PET2K | UV korumalı PET | 0.5mm (2 kat) | ✓ | ✓ | Yüksek |
| PETB | PET sert | 1mm | ✓ | Sınırlı | Orta |
| PETG15 | PETG | 1.5mm | ✓ | ✓ | Yüksek |
| AC1.5 | Akrilik | 1.5mm | ✓ | ✓ | Çizilme riski |

### 4.2 Dış Mekan (Outdoor) Malzeme Kuralları

**ZORUNLU Malzemeler — Dış Mekan:**
1. **GLV/GLVB arkalık** (galvaniz — pas önleme)
2. **UV korumalı ön yüzey** (PET2K veya PETG)
3. **Su geçirmez conta (WP - WaterProof)** — çerçeve kenarlarında silikon conta
4. **LED modüllerinde su geçirmez kaplama** (waterproofMt)

---

## 5. PLASTİK VE AKRİLİK MALZEMELER

### 5.1 Akrilik / PMMA (Polimetil Metakrilat)

**Kullanım:** LED ışıklı ürünlerde LED bar dağıtıcı yüzey, ön panel, dekoratif parçalar.

**Özellikler:**
- Yoğunluk: 1.19 g/cm³
- Geçirgenlik: %92 (camdan daha yüksek)
- Darbe dayanımı: camdan 10x daha dayanıklı
- UV dayanımı: sararmaya karşı dayanıklı (kaliteye bağlı)
- İşlenebilirlik: laser kesim, CNC işleme, termoform

**Fiyat Endeksleri (OresQuote motor verileri):**
- Akrilik dökme (dokme): ~25 €/m²
- Akrilik çekme (çekme): ~15 €/m² — daha ekonomik
- Akrilik + Forex (复合板): ~32 €/m²

### 5.2 Polikarbonat (PC)

**Kullanım:** B1 yanmaz uygulamalar, dayanıklı ön yüzey.
- Darbe dayanımı: akrilikten ~25x daha dayanıklı
- UV dayanımı: iyi (UV korumalı tipler mevcut)
- Kalınlık: 0.5mm–10mm

---

## 6. BAĞLANTI VE MONTAJ AKSESUARLARI

### 6.1 Köşe Birleştirme (Corner)

| Tip | Kullanım | Açıklama |
|-----|---------|----------|
| Vida + köşe braketi | Standart çerçeve | Alüminyum köşe, vida ile birleştirme |
| Lazer kaynak | Profesyonel imalat | Alüminyum köşe kaynatma, dayanıklı |
| Snap köşe (PFSS) | Snap frame | 45° gonye, tak-çıkar |
| Rondo köşe (PFRS) | Rounded frame | Yuvarlak köşe, dekoratif |

**Köşe maliyeti (OresQuote verileri):**
- Köşe başı: ~0.07 €/adet (standart)
- Köşe sayısı: tek taraflı = 4, çift taraflı = 8

### 6.2 Germe ve Sabitleme

| Aksesuar | Birim fiyat | Kullanım |
|----------|-------------|----------|
| Z Profil (askı) | 0.80 €/mt | Akrilik LED'li tekstil askı |
| Galvaniz atkı profili | 0.80 €/mt | Zemin LED'li destek |
| Destek profili (atkı) | 2.85 €/mt | Standart tekstil stand atkı |
| Sigma lock (kilit) | 0.40 €/adet | Profil kenetleme |
| Konnektör | 0.60 €/adet | Profil birleştirme |
| Hanger set (askı) | 4.5 €/set | Tavandan asım |

**Atkı (destek profili) Hesabı:**
```
Dikey atkı sayısı = (genişlik / 1.5m) - 1  (genişlik > 1.5m ise)
Yatay atkı sayısı = (yükseklik / 1.5m) - 1  (yükseklik > 1.5m ise)
Toplam atkı mt = dikey × yükseklik + yatay × genişlik
```

---

## 7. BOYA VE YÜZEY İŞLEM MALİYETLERİ

### 7.1 Boya Faktörü (Boya Faktörü = €/m)

**Formül:** Boya farkı = çevre (m) × boya faktörü (€/m)

| Boya Tipi | €/m | Açıklama |
|-----------|-----|----------|
| Elektrostatik toz boya | 1.25 €/m | Standart boya faktörü |
| Özel RAL (定制) | Değişken | Talebe göre |
| Eloksal | 0 (varsayılan) | Doğal yüzey, ek boya yok |

**Örnek hesap (A4 = 210×297mm, çevre = 1.014m):**
```
Toz boya farkı = 1.014m × 1.25 €/m = 1.27€
Eloksal = 0€ (varsayılan)
```

---

## 8. ÖZEL UYGULAMA KURALLARI

### 8.1 WP (WaterProof — Su Geçirmez) Zorunlulukları

Dış mekan uygulamalarında **WP** seçildiğinde:
1. ✅ Tüm LED modüller su geçirmez kaplamalı olmalı
2. ✅ Çerçeve kenarları silikon contalı
3. ✅ Arka kapak contalı (su sızdırmazlık)
4. ✅ Galvaniz arkalık zorunlu
5. ✅ UV korumalı ön yüzey zorunlu (PET2K veya PETG)

### 8.2 B1 Yanmaz Sertifikalı Uygulamalar

**Zorunlu Kombinasyon:**
- Galvaniz arkalık (GS veya galvaniz)
- Polikarbonat ön koruma
- İç mekan duvar tipi (WM) uygulamalar

**B1 Nedir?** Avrupa yangın sertifikasyon standardı (EN 13501-1). Alüminyum kompozit paneller ve polikarbonat kullanımı zorunlu.

### 8.3 Lazer Kesim ve Lazer Kaynak

**Lazer Kesim:**
- Malzemeler: Akrilik, polikarbonat, alüminyum (nadir, özel)
- Kesim kalınlığı: 1–10mm (akrilik için)

**Lazer Kaynak (Alüminyum):**
- Alüminyum profillerin köşe birleştirmesinde kullanılır
- Alternatifi: vida + köşe braketi (daha hızlı, sökülebilir)
- TIG/MIG Kaynak: Alüminyum alaşımları için argon gaz korumalı TIG kaynak yaygın

---

## 9. HIZLI KARAR TABLOSU — Malzeme Seçimi

| Soru | Cevap | Malzeme |
|------|-------|---------|
| Dış mekan mı? | Evet | GLVB arkalık + PET2K ön + WP conta |
| UV koruma gerekli mi? | Evet | PET2K veya PETG |
| İç mekan ışıklı mı? | Evet | Akrilik/Foreks 32 €/m² |
| B1 sertifika gerekli mi? | Evet | Galvaniz + polikarbonat |
| Hafif ürün mü? | Evet | Polistiren (PSB) arkalık |
| Premium görünüm mü? | Evet | Akrilik 1.5mm + krom köşe |
| Ekonomik ürün mü? | Evet | PS arkalık + PVC ön |
| Mıknatıslı mı? | Evet | mkntsSerit 1.5 €/mt + çekme akrilik |

---

## 10. BOM MALİYET ANALİZİ İÇİN HESAPLAMA ŞABLONU

### Standart LED Light Box (LLBS) BOM:
```
1. Alüminyum profil (çevre × profil fiyatı)
   = (2 × (en + boy) / 1000) × profil_€/mt

2. Akrilik/Foreks ön yüzey (alan × m² fiyatı)
   = (en × boy / 1,000,000) × 32 €/m²

3. LED bar (çevre veya boy × LED fiyatı)
   = (kısa kenar < 300mm ? boy : boy × 2) / 1000 × 4.2 €/mt

4. Köşe parçaları (adet × birim fiyat)
   = köşe_sayısı × 0.07 €

5. Yaylar (adet × birim fiyat)
   = yay_sayısı × 0.01 €

6. Kablo seti
   = adaptör × 15 € + kablo_seti × 3 €

7. Boya farkı (eloksal değilse)
   = çevre × boya_faktörü (1.25 €/m)

8. Ambalaj
   = alan_m² × 1.5 €

TOPLAM HAM MALİYET = Σ(1–8)
```

---

## 11. KAYNAK VE İLERİ OKUMA

### Teknik Standartlar
- EN 13501-1: Yangın sınıflandırması (B1 = EN 13501-1 B-s1,d0)
- EN 573-3: Alüminyum alaşım kimlik numaraları
- DIN 17611: Alüminyum eloksal kaplama standartları

### Malzeme Tedarikçileri (Endüstriyel)
- Alüminyum profil: Novem (Audi), Sapa (Hydro), Schüco
- LED: Osram, Cree, Seoul Semiconductor
- Akrilik: Evonik (PLEXIGLAS), Altuglas
- Polikarbonat: Sabic (Lexan), Covestro (Makrolon)

---

*Bu belge BOM maliyet analizinde kullanılacak teknik bilgileri içerir. Güncel fiyatlar için pricing JSON dosyalarındaki malzeme birim fiyatları kullanılmalıdır.*