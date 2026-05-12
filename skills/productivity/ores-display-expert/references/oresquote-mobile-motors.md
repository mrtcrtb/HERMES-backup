# OresQuote Mobile v1.19 — Bot Motorları Detaylı Referans

Kaynak: `oresquote-mobile-v1.19-claude-code-ready/oresquote-claude-code/src/lib/`

## Genel Varsayılanlar (tüm motorlarda)

```javascript
fireRate      = varies by bot (see below)
laborCost     = 15%
overhead      = 10%
profitMargin  = 50%
```

---

## 1. Tekstilbot (`tekstilbot.ts`)

**4 varyant:** `yandan_led` · `zemin_led` · `pro` · `akrilik_led`

**GlobalDefaults:**
```javascript
fireRate: 5,  // katalog_hesapla.py'den farklı! (OQ=5%, kat=3%)
```

### LED Formülleri

```javascript
// YANDAN LED
enKisaMt = Math.min(wMt, hMt)
enUzunMt = Math.max(wMt, hMt)
ledMt = enKisaMt > 3 ? (enUzunMt - 0.05) * 4 : (enUzunMt - 0.05) * 2

// ZEMİN LED
ledModulSay = Math.max(0, Math.floor(((enKisaMm - 80) / 75) + 1))
ledMt = ledModulSay * enUzunMt

// AKRİLİK LED
ledMt = enKisaMm < 300 ? enUzunMt : enUzunMt * 2

// PRO: LED yok
```

### Adaptör Hesabı

```javascript
// Yandan: ceil(ledMt * 1.56 / 8.33) adet × 15€
// Zemin:   ceil(0.6 * ledMt / 8.33) adet × 15€
// Akrilik: step function
if (amper <= 2)  return 5
if (amper === 3) return 8
if (amper <= 5)  return 9
if (amper <= 8)  return 10.5
if (amper <= 12) return 12
return amper
```

### Kaskad (applyFinancials)

```javascript
hamMaliyet = aluminumCost + colorDiff + fabric + print + led + adaptor + kablo
            + akrilikSabit + zProfil + supportProfile + accessories + packaging

fireCost     = hamMaliyet * (fireRate/100)          // ham üzerinden
totalWithFire = hamMaliyet + fireCost
laborEuro    = totalWithFire * (laborCost/100)        // fire sonrası toplam üzerinden
overheadEuro = totalWithFire * (overhead/100)
totalCostBase = totalWithFire + laborEuro + overheadEuro
profitEuro   = totalCostBase * (profitMargin/100)
salesPrice   = totalCostBase + profitEuro
```

Kaskad çarpanı: ×1.05 × 1.15 × 1.10 × 1.50 = **1.9734**

### Destek Profili (atkı)

```javascript
vSup = wMt > 1.5 ? Math.ceil(wMt/1.5) - 1 : 0
hSup = hMt > 1.5 ? Math.ceil(hMt/1.5) - 1 : 0
toplamMt = vSup * hMt + hSup * wMt
intersection = vSup * hSup
sigmaAdet = (vSup + hSup) * 2 + intersection * 2
supportProfileCost = toplamMt * materials.supportMtPrice  // 2.85€/mt
sigmaLockCost = sigmaAdet * materials.sigmaLock          // 0.40€
```

---

## 2. Framebot (`framebot.ts`)

**Model:** PFSS veya PFRS

**GlobalDefaults:**
```javascript
fireRate: 4,  // Tekstilbot'tan farklı
```

### Profil Kesim

```javascript
cutW = model === 'PFSS' ? posterW + 40 : posterW - 18
cutH = model === 'PFSS' ? posterH + 40 : posterH - 18
profileMtRaw = 2 * ((cutW + cutH) / 1000)
profileMt = Math.round(profileMtRaw * (1 + wasteRate/100) * 100) / 100
```

### Kaskad — KRİTİK FARK

Framebot'ta fire/işçilik/GG **ham toplam üzerinden** hesaplanır (fire sonrası toplam üzerinden DEĞİL):

```javascript
rawTotal = costProfile + costColor + costBacking + costProtection
          + costSpring + costCorners + costScrewKit
          + costPackNaylon + costPackKutu + costTape + costPrinting + costLockSet

costWaste    = rawTotal * (fireRate/100)      // ham üzerinden!
laborValue   = rawTotal * (laborCost/100)       // ham üzerinden!
overheadValue = rawTotal * (overhead/100)       // ham üzerinden!
afterLabor   = rawTotal + costWaste + laborValue
unitCostTotal = afterLabor + overheadValue
salesPrice   = unitCostTotal * (1 + profitMargin/100)
```

### Yay Sayısı

```javascript
springCount = Math.round(((posterW + posterH) * 2) / 200)
```

### Su Geçirmez

```javascript
if (isWaterproof) {
    costWaterproof = rawTotal * 0.18
    rawTotal *= 1.18
}
```

### Profil Fiyatları (€/mt)

| Profil | Fiyat |
|--------|-------|
| 20mm | 1.155 |
| 25mm | 1.182 |
| 28mm | 1.682 |
| 30mm | 1.227 |
| 32mm | 1.818 |
| 35mm | 1.727 |
| 38mm | 2.045 |
| 40mm | 2.091 |
| 46mm | 2.273 |
| 70mm | 2.909 |
| 80mm | 4.636 |

### Backing Fiyatları (€/m²)

| Kod | Açıklama | Fiyat |
|-----|---------|-------|
| NONE | — | 0 |
| PP | PP Oluklu Gri | 2.03 |
| PS | Polistiren Gri | 2.58 |
| PSB | Polistiren Beyaz | 2.80 |
| GLV | Galvaniz Ham | 3.45 |
| GLVB | Galvaniz Beyaz | 3.89 |
| PETB | PET 1mm | 4.65 |
| AL | Alüminyum | 9.85 |
| EM | Emaye | 19.64 |

### Koruma Fiyatları (€/m²)

| Kod | Açıklama | Fiyat |
|-----|---------|-------|
| NONE | — | 0 |
| PET | PVC 0.5mm | 1.91 |
| PET2K | PET UV 0.5mm | 2.31 |
| PETB | PET 1mm | 4.65 |
| PC1 | Polikarbon SFF 1mm | 5.27 |
| AC1.5 | Akrilik 1.5mm | 6.45 |
| PETG15 | PETG 1.5mm | 7.97 |

### Renk Fiyatları (€/mt)

| Kod | Açıklama | Fiyat |
|-----|---------|-------|
| MEV1 | Gümüş Eloksal | 0 |
| WHITE | Beyaz | 0.18 |
| BLACK | Siyah | 0.20 |
| GREY | Gri | 0.20 |
| RED | Kırmızı | 0.22 |
| BLUE | Mavi | 0.22 |
| GOLD | Altın Eloksal | 0.25 |
| CHROME | Krom | 0.30 |
| WOOD | Ahşap Efekt | 0.28 |
| R999 | Özel RAL | 0.35 |

---

## 3. LLBS (`llbs.ts`)

**2 varyant:** SS (tek taraflı) · CT (çift taraflı)

### LED Formülü (akrilik_led ile aynı)

```javascript
ledMt = enKisaMm < 300 ? enUzunMt : enUzunMt * 2
```

### Kaskad — rawTotal tabanlı (Framebot ile aynı)

```javascript
costWaste    = rawTotal * (fireRate/100)      // ham üzerinden!
laborValue   = rawTotal * (laborCost/100)
overheadValue = rawTotal * (overhead/100)
afterLabor   = rawTotal + costWaste + laborValue
unitCostTotal = afterLabor + overheadValue
salesPrice   = unitCostTotal * (1 + profitMargin/100)
```

### Profil Fiyatları (€/mt)

| Profil | SS Fiyat | CT Fiyat |
|--------|---------|---------|
| 25Led | 2.0 | 2.6 |
| 30Led | 2.1 | 2.75 |
| 35Led | 2.25 | 2.95 |
| 46LedD | — | 4.5 |

### Akrilik Fiyatları (€/m²)

| Varyant | Fiyat |
|---------|-------|
| SS | 32 |
| CT | 48 |

### Su Geçirmez

```javascript
costWaterproof = outerPerimMt * 0.80  // €/mt
```

---

## 4. Magnetbot (`magnet.ts`)

**2 uygulama:** single · double_hanging

### LED

```javascript
ledMt = Math.max(wMt, hMt) * 2 * sideMultiplier  // tek=1, çift=2
```

### Akrilik (her ikisi de sabit)

```javascript
akrilikDokmeCost = areaM2 * sideMultiplier * 25   // €/m²
akrilikCekmeCost = areaM2 * sideMultiplier * 15   // €/m²
```

### Mıknatıs Şerit

```javascript
mkntsSeritMt = afisPerimeterMt * sideMultiplier
mkntsSeritCost = mkntsSeritMt * 1.50  // €/mt
```

### Kaskad — hamMaliyet tabanlı (Tekstilbot ile aynı)

```javascript
fireCost     = hamMaliyet * (fireRate/100)
totalWithFire = hamMaliyet + fireCost
laborEuro    = totalWithFire * (laborCost/100)   // fire sonrası!
overheadEuro = totalWithFire * (overhead/100)
```

### Galvaniz Atkı

```javascript
galvanizAtkiMt = areaM2 > 1.5 ? kisaKenarMt : 0
```

---

## 5. A-Pano (`apano.ts`)

### Mantık

A-pano = 2 adet Snap Frame çerçeve + kutu profil + aksesuar + koli

### SF Çerçeve Hesabı

```javascript
// SF çağrısında: fire=0, labor=0, overhead=0, profit=0
// Sadece ham maliyet + WP alınır
sfNet = (sfRawTotal - sfPackaging) * 2
```

### Kutu Profil Kesim

| Uzun Kenar | Kesim mm |
|-----------|---------|
| ≤594mm (A2) | 940 |
| ≤700mm (B2) | 980 |
| ≤1000mm (A1/B1) | 1180 |
| ≤1189mm (A0) | 1440 |
| ≤1400mm (B0) | 1650 |
| >1400mm | uzun+250mm, 0.05mt yuvarla |

### Kutu Profil Birim (€/mt)

| Tip | Fiyat |
|-----|-------|
| standart (iç mekan, ham galvaniz) | 0.95 |
| wp (dış mekan, gümüş eloksal) | 1.15 |
| boyalı (renkli, MEV1 hariç) | 1.30 |

### Koli ve Aksesuar

| Ebat | Koli (€/m²) | Aksesuar (€) |
|------|-------------|-------------|
| ≤B1 (≤1000mm) | 2.50 | 1.50 |
| ≥A0 (>1000mm) | 3.00 | 3.50 |

### Kaskad — hamMaliyet tabanlı

```javascript
hamMaliyet = cerceveCost + kutuProfilCost + aksesuar + koli
fire = hamMaliyet * wasteRate/100
laborValue = hamMaliyet * laborCost/100   // ham üzerinden (Framebot/LLBS değil!)
overheadValue = hamMaliyet * overhead/100
```

---

## Kaskad Taban Karşılaştırması

| Motor | Fire/İşçilik/GG Tabanı |
|-------|------------------------|
| Tekstilbot | hamMaliyet (fire sonrası toplam) |
| Magnetbot | hamMaliyet (fire sonrası toplam) |
| A-Pano | hamMaliyet (ham toplam, fire sonrası değil) |
| Framebot | rawTotal (doğrudan ham toplam) |
| LLBS | rawTotal (doğrudan ham toplam) |

---

## Standart Ebat Tabloları

### A-Pano Ebatları
```
B2=500×700 | A1=594×841 | B1=700×1000 | A0=841×1189 | B0=1000×1400
```

### Framebot/LLBS Ebatları
```
A5=148×210 | A4=210×297 | A3=297×420 | A2=420×594 | A1=594×841 | A0=841×1189
B3=350×500 | B2=500×700 | B1=700×1000 | B0=1000×1400
```

### Yakın Standart Ebat Karşılaştırma Yöntemi

1. Verilen ölçüyü standart ebat tablosundan en yakına match et
2. Mutlak farkı göster (mm ve % olarak)
3. Her iki fiyatı da ver: katalog fiyatı + bot hesabı
4. Fark yorumu: neden farklı? (alan artışı, profil kesimi, aksesuar kategorisi değişimi)

```javascript
// Yakın ebat match fonksiyonu örneği (A-Pano)
const APANO_STANDART = {
  B2: [500, 700],
  A1: [594, 841],
  B1: [700, 1000],
  A0: [841, 1189],
  B0: [1000, 1400],
}

function findNearestStandart(w, h) {
  const longSide = Math.max(w, h)
  let nearest = null, minDiff = Infinity
  for (const [code, [bw, bh]] of Object.entries(APANO_STANDART)) {
    const diff = Math.abs(longSide - Math.max(bw, bh))
    if (diff < minDiff) { minDiff = diff; nearest = code }
  }
  return nearest
}
```
