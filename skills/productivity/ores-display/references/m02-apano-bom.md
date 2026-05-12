# M02 A-Pano — SWSD/SWRD Detaylı BOM Analizi

> Tarih: 2026-05-10
> Kaynak: BOM Excel Sheet1 (682 M02 ürünü analiz edildi)

---

## SWSD Kodlama Mantığı

```
M02 SWSD [MODEL] [KALINLIK] [EBAT] [KORUMA] [RENK] [EK]
```

### Kalınlık Seçenekleri

| Kalınlık | Kullanım | Gövde Profil |
|----------|----------|--------------|
| 25mm | İnce gövde, hafif | İnce sac |
| 35mm | Standart | 35mm L lama |
| 46mm | Ağır, büyük ebat | 46mm L lama |

### Standart Ebatlar

| Kod | mm (G×Y) | Açıklama |
|-----|-----------|----------|
| 042060 | 420×600 | A2 |
| 050070 | 500×700 | B2 |
| 060084 | 594×841 | A1 |
| 070100 | 700×1000 | B1 |

### Model Tipleri

| Model | Açıklama |
|-------|----------|
| (boş) | Standart SWSD |
| STORMDUO | Çift taraflı ağır |
| CITY | Şehir içi tabel |
| ECO | Ekonomik, budget |
| HA | Hareketli Alınlık |

### Koruma Kodları

| Kod | Açıklama | Zorunlu Malzeme |
|-----|----------|-----------------|
| WP | WaterProof | EPDM conta + Su deposu |
| (boş) | İç mekan | Standart |

---

## SWSD 35 A1 WP BOM Detayı

**Ürün:** `M02 SWSD 35 060084 WP R9005`
**Toplam Bileşen:** ~19 malzeme

### Maliyet Dağılımı (Tahmini €40-50)

| Kategori | Toplam | Örnek Malzeme |
|----------|--------|----------------|
| PROFIL | ~17€ | L Lama (2×), Alt Profil, Üst Kapak |
| TABAN | ~9€ | Su Deposu Plastik (28LT) |
| MEKANİZMA | ~5€ | Yaylar (28 adet) |
| CONTA | ~1€ | EPDM Bant |
| ÖN KORUMA | ~2.4€ | PET UV |
| MONTAJ | ~2€ | Civata, Perçin, Köşebent |

### Temel Malzemeler

| Malzeme | Miktar | Birim€ | Toplam€ |
|---------|--------|--------|---------|
| L LAMA SWING 35 LİK RAL9005 | 2 | 2.87 | 5.75€ |
| ALT PROFİL 35 LİK SWING ÇİFT TARAFLI | 3.4m | 1.77 | 6.00€ |
| ÜST KAPAK 35 LİK RAL9005 | 6.8m | 0.78 | 5.30€ |
| SU DEPOSU PLASTIK 28LT | 1 | 8.06 | 8.06€ |
| YAY SWING CEKME KISA | 2 | 1.62 | 3.25€ |
| BANT EPDM 13mm | 0.4 | 2.50 | 1.00€ |
| PET UV 0.5mm | 1 | 2.39 | 2.39€ |

---

## SWSD vs SWRD Farkı

### SWSD (Gönye - 90° Köşe)
- Köşe: 90° gonye kesim
- L lama: Düz kesim
- Daha keskin görünüm

### SWRD (Rondo - Yuvarlak Köşe)
- Köşe: Rondo profilli
- Yuvarlak kenar
- Daha güvenli (sivri kenar yok)
- Premium görünüm

---

## WP (WaterProof) Özellikleri

### WP Zorunlu Malzemeleri:
- **BANT EPDM** — Kenar contası (13mm, 2mm kalınlık)
- **SU DEPOSU** — Plastik, 28LT kapasite
- **PET UV** — UV korumalı ön yüzey

### WP Olmayan (İç Mekan):
- Su deposu yok
- EPDM conta yok
- Standart PET veya PVC

---

## Renk Seçenekleri ve Maliyet

| Kod | Renk | L Lama (€/adet) | Not |
|-----|------|------------------|-----|
| R9005 | Siyah | 2.87€ | Toz boya |
| R9006 | Gri Texture | 2.94€ | Toz boya |
| HAM | Ham | 2.53€ | Boyasız |

**Boya Maliyeti Farkı:** RAL9005 vs HAM = ~0.34€/ayak

---

## Üretim Aşamaları

1. **KESİM** — L Lama, Alt profil, Üst kapak
2. **BÜKÜM** — L lama bükümü, Rondo köşe (SWRD)
3. **MONTAJ** — L lama + alt profil, mekanizma, köşebentler
4. **BOYA** — Toz boya (varsa)
5. **SU DEPOSU** — Plastik depo montajı
6. **ÖN KORUMA** — PET UV yapıştırma
7. **PAKETLEME** — Karton kutu

---

## Özet Karşılaştırma

| Özellik | SWSD 35 A1 WP | SWSD 35 A1 | SWRD 35 A1 WP |
|---------|---------------|------------|---------------|
| Köşe | Gönye (90°) | Gönye | Rondo |
| Su Deposu | Var | Yok | Var |
| EPDM Conta | Var | Yok | Var |
| Tahmini Maliyet | €40-50 | €30-35 | €42-52 |
