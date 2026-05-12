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

| LED Tipi | m başına fiyat (€) | Kullanım | Teknik Özellik |
|----------|--------------------|----------|----------------|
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

**Blackout kumaş (kms2):** Poliester bazlı, ışık geçirmezlik %100'e yakın. Reklam görsellerinin arkasının görünmesini engeller.

---

## 4. ÖN KORUMA VE YÜZEY KORUMA (Front Protection)

### 4.1 Koruma Malzemeleri — İç/Dış Mekan Karşılaştırması

| Kod | Malzeme | Kalınlık | İç Mekan | Dış Mekan | UV Dayanımı | Kırılganlık |
|-----|---------|----------|----------|-----------|-------------|-------------|
| NONE | Korumasız | — | ✓ | ✗ | — | — |
| PET | Şeffaf PVC | 0.5mm | ✓ | ✗ | Zayıf | Esnek, dayanıklı |
| PET2K | UV korumalı PET | 0.5mm (2 kat) | ✓ | ✓ | Yüksek | Çift katman |
| PETB | PET sert | 1mm | ✓ | Sınırlı | Orta | Sert, kırılabilir |
| PETG15 | PETG | 1.5mm | ✓ | ✓ | Yüksek | Darbeye dayanıklı |
| AC1.5 | Akrilik | 1.5mm | ✓ | ✓ | Çizilme riski | Yüksek şeffaflık |

### 4.2 Dış Mekan (Outdoor) Malzeme Kuralları

**ZORUNLU Malzemeler — Dış Mekan:**
1. **GLV/GLVB arkalık** (galvaniz — pas önleme)
2. **UV korumalı ön yüzey** (PET2K veya PETG)
3. **Su geçirmez conta (WP - WaterProof)** — çerçeve kenarlarında silikon conta
4. **LED modüllerinde su geçirmez kaplama** (waterproofMt)

**Dış Mekan Görsel Baskı:**
- **Kumaş:** UV baskıya dayanıklı tekstil (dış mekan gradutekstil)
- **Baskı ayrıca lamine edilmeli** (lamine = baskı yüzeyinin korunması)
- **Mürekkep:** UV-cured mürekkep şart (solmazlık için)

### 4.3 İç Mekan Malzeme Seçimi

| Uygulama | Önerilen Malzeme | Sebep |
|----------|-------------------|-------|
| Işıklı iç mekan | Şeffaf PVC veya Akrilik | Yüksek şeffaflık, LED ışık geçişi |
| Işıksız iç mekan | Polistiren veya kompozit | Ekonomik, hafif |
| Mağaza dekorasyonu | Akrilik 1.5mm | Premium görünüm, yüksek şeffaflık |
| Tekstil stand | Blackout kumaş + kompozit | Işık yalıtımı + düz yüzey |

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

**Forex (PVC köpük levha):**
- Yoğunluk: 0.50–0.70 g/cm³
- Kalınlık: 2.7mm, 3mm, 5mm
- Kullanım: Hafif ön panel, arkalık desteği
- İç mekan uygulamaları

### 5.2 Polikarbonat (PC)

**Kullanım:** B1 yanmaz uygulamalar, dayanıklı ön yüzey.

**Özellikler:**
- Darbe dayanımı: akrilikten ~25x daha dayanıklı
- UV dayanımı: iyi (UV korumalı tipler mevcut)
- Kalınlık: 0.5mm–10mm
- Eğilme mukavemeti: ~90 MPa

### 5.3 Polistiren (PS)

**Kullanım:** İç mekan arkalık, ekonomik uygulamalar.
- Kırılgan, düşük maliyet
- Beyaz (PSB) ve gri (PS) seçenekleri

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

### 6.3 Yay (Spring) — Magnet ve Snap Frame

| Boyut | Kullanım | Fiyat |
|-------|---------|-------|
| 25mm yay | 25mm profil | 0.01 €/adet |
| 30mm yay | 30mm profil | 0.01 €/adet |
| 35mm yay | 35mm profil | 0.01 €/adet |
| 46mm yay | 46mm profil | 0.01 €/adet |

**Mıknatıslı çerçeve (Magnet):** Alüminyum profile entegre mıknatıs şeriti (mkntsSerit), mıknatıs tutucu. Ön panel mıknatısla tutturulur — alet gerektirmez.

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

### 7.2 Boyama Süreçleri

| Süreç | Sıcaklık | Kalınlık | Dayanıklılık |
|-------|----------|----------|--------------|
| Eloksal (anodizing) | Oda sıcaklığı (elektrolitik) | 5–25 mikron | Çizilmeye dayanıklı |
| Toz boya (powder coating) | 180–200°C fırın | 60–120 mikron | UV + korozyon |
| Sıvı boya (wet paint) | Oda sıcaklığı/kurutma | 20–40 mikron | Düşük dayanım |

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
- FT (Front Tape) ile birlikte kullanılabilir

**B1 Nedir?** Avrupa yangın sertifikasyon standardı (EN 13501-1). Alüminyum kompozit paneller ve polikarbonat kullanımı zorunlu.

### 8.3 Lazer Kesim ve Lazer Kaynak

**Lazer Kesim:**
- Malzemeler: Akrilik, polikarbonat, alüminyum (nadir, özel)
- Kesim kalınlığı: 1–10mm (akrilik için)
- Kenar kalitesi: Pürüzsüz, işlem gerektirmez

**Lazer Kaynak (Alüminyum):**
- Alüminyum profillerin köşe birleştirmesinde kullanılır
- Alternatifi: vida + köşe braketi (daha hızlı, sökülebilir)
- **ORES üretiminde hangi yöntem kullanıldığı ürüne göre değişir**

**TIG/MIG Kaynak:**
- Alüminyum alaşımları için argon gaz korumalı TIG kaynak yaygın
- Mg ve Si içeren alaşımlar (6063, 6061) kaynaklanabilir

---

## 9. AMBALAJ VE LOJISTİK

### 9.1 Ambalaj Maliyet Kalemleri

| Kalem | €/m² | Kullanım |
|-------|------|----------|
| Ambalaj (m² başına) | 1.5 €/m² | Tekstil stand |
| Paketleme (m² başına) | 0.16–0.68 €/m² | LLBS, magnet |
| Paketleme faktörü | 2.2 | Genel katsayı |

### 9.2 Taşıma Koşulları

- **Kırılgan ürünler:** Köşe koruyucu + köpük ambalaj
- **Akrilik yüzeyler:** Koruyucu film (push film) şart
- **Dış mekan ürünleri:** Su geçirmez paketleme (streç film + kuru mendil)

---

## 10. ÜRÜN AİLESİNE GÖRE MALZEME ÖZETİ

### M01 — Snap Frame (PFSS/PFRS)
- **Profil:** 25–46mm alüminyum ekstrüzyon
- **Köşe:** 45° gonye veya yuvarlak
- **Arkalık:** AL, GLV, PS, PP (seçime bağlı)
- **Ön koruma:** NONE, PET, PETB, PETG, AC1.5
- **Renk:** Eloksal varsayılan, RAL boyalı
- **Özel:** WP (dış mekan), B1 (yanmaz)

### M02 — A-Pano (APSD/APRD)
- **Profil:** 32mm alüminyum çerçeve
- **Arkalık:** Galvaniz zorunlu (dış mekan)
- **Ön koruma:** Şeffaf PVC (WP'li versiyonlarda contalı)
- **Taban:** Ağırlıklı taban (su veya kum dolgulu)
- **Özel:** WP (dış mekan, contalı)

### M03 — LED Light Box (Tek/Çift Taraflı)
- **Profil:** 25–46mm LED profili
- **LED:** 4.2 €/mt standart LED bar
- **Akrilik/Foreks:** 32 €/m² (ön yüzey dağıtıcı)
- **Arkalık:** AL (iç mekan), GLV (dış mekan)
- **Montaj:** Askı, duvar, ayaklı

### M03 LLM — Magnet LED Frame
- **Profil:** Standart LED profil + mıknatıs şeridi
- **LED:** 4.2 €/mt
- **Akrilik:** Dokme (25 €/m²) veya çekme (15 €/m²)
- **Mıknatıs şeridi:** 1.5 €/mt
- **Avantaj:** Alet gerektirmez montaj

### T01–T99 — Tekstil Stand
- **Profil:** FF75/FF95/FF110/FF150/FF160
- **Kumaş:** UV baskılı tekstil
- **Arkalık:** kom3 (kompozit 3mm), galvaniz, blackout (kms2)
- **LED:** Yandan (18 €/mt), zemin (2 €/mt), akrilik (4.2 €/mt)
- **Destek:** Galvaniz atkı + sigma lock sistemi

---

## 11. BOM MALİYET ANALİZİ İÇİN HESAPLAMA ŞABLONU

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

### Tekstil Stand (Yandan LED) BOM:
```
1. Alüminyum profil (FF profil × çevre)
2. Kumaş (alan × UV baskı fiyatı)
3. LED şerit (yandan montaj, çevre × 18 €/mt)
4. Galvaniz destek profili (atkı hesabı)
5. Sigma lock + konnektör
6. Askı seti
7. Kompozit arkalık (opsiyonel)
8. Ambalaj
```

---

## 12. HIZLI KARAR TABLOSU — Malzeme Seçimi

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

## 13. KAYNAK VE İLERİ OKUMA

### Teknik Standartlar
- EN 13501-1: Yangın sınıflandırması (B1 = EN 13501-1 B-s1,d0)
- EN 573-3: Alüminyum alaşım kimlik numaraları
- DIN 17611: Alüminyum eloksal kaplama standartları
- EN  ISO  2768-1: Genel toleranslar

### Malzeme Tedarikçileri (Endüstriyel)
- Alüminyum profil: Novem (Audi), Sapa (Hydro), Schüco
- LED: Osram, Cree, Seoul Semiconductor
- Akrilik: Evonik (PLEXIGLAS), Altuglas
- Polikarbonat: Sabic (Lexan), Covestro (Makrolon)

---

*Bu belge BOM maliyet analizinde kullanılacak teknik bilgileri içerir. Güncel fiyatlar için pricing JSON dosyalarındaki malzeme birim fiyatları kullanılmalıdır.*