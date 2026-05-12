# ORES Display — Kod Kısaltmaları Sözlüğü

## Ürün Ailesi Kodları (M*)
| Kod | Açıklama |
|-----|----------|
| M01 | Afiş Çerçeveleri |
| M02 | Kaldırım Panoları |
| M03 | Işıklı Ürünler (LED lightbox) |
| M04 | Bilgilendirme Panoları |
| M05 | Poster Standlar |
| M06 | Broşür Standlar |
| M07 | Dinamik Standlar |
| M08 | Chrome Line |
| M09 | Tekstil Çerçeveler |
| M10 | İlan Panoları |
| M11 | Masalar |
| M12 | Bariyer Sistemleri |
| M13 | Teşhir&Vitrin Ürünler |
| M14 | Taşınabilir Fuar Standları |
| M15 | Germe Standlar |
| M16 | Dijital Sunum Standları |
| M17 | Yazı Tahtaları |
| M18 | Centro |
| M19 | Mimari Yönlendirmeler |
| M20 | Akrilik Ürünler |
| M21 | Outdoor Ürünler |
| M22 | Hijyen Ürünleri |
| M26 | Demir-Ahsap Ürünler |
| S01-S90 | Yardımcı Malzemeler |
| T01-T99 | Ticari Mallar |
| PRJ | Proje/Özel ürünler |

---

## Ürün Kod Yapısı — Katalog Ürünleri

### Format: `MXX TIPO KisaKod Boyut`
Örnek: `M03 LLB S EL 25 021030`

| Parça | Değer | Açıklama |
|-------|-------|----------|
| MXX | M03 | Ürün ailesi |
| TIPO | LLB | Tip: LED Light Box |
| AltTip | S | S=Single (tek taraflı), D=Double (çift taraflı) |
| Özellik | EL | EL=LED'li, LL=LightLer |
| Profil | 25 | Profil genişliği (mm) |
| Boyut | 021030 | 0210×300mm (A4) |

### Yaygın Tip Kodları

| Kod | Açıklama | Örnek |
|-----|----------|-------|
| PFSS | Poster Frame Snap Single | M01 PFSS 25 021030 |
| PFRS | Poster Frame Rail Single | M01 PFRS 25 021030 |
| PFSD | Poster Frame Snap Double | M01 PFSD 25 050070 |
| LLB/ LLBS | LED Light Box / Single | M03 LLB S EL 25 |
| SWSD | SideWalk Display | M02 SWSD 35 WP |
| MWSD | Medium SW Display | M02 MWSD 46 |
| APSD | A-Pano Display | M10 APSD 25 |
| FF | Tekstil Çerçeve Profili | M09 FF 95 |
| SC | Standing Clip / İlan Panosu | M10 SC MXS |
| BS | Broşür Stand | M06 BS 342 D |

### Özellik Kısaltmaları

| Kod | Açıklama | Not |
|-----|----------|-----|
| WP | WaterProof (su geçirmez) | M02 SWSD 35 **WP** |
| EL | LED'li | M03 LLB S **EL** 25 |
| D | Double (çift taraflı) | M03 LLB **D** EL 25 |
| S | Single (tek taraflı) | M03 LLB **S** EL 25 |
| B | Back (arkalıklı) | PF**B**S |
| R | Rail (raylı) | PF**R**S |
| CT | Counter (tezgah üstü) | |
| TC | Tam Cam (tam camlı) | M10 SC MXS...**TC** |
| Rxxxx | RAL rengi | R9005=RAL9005 Siyah |

---

## Malzeme Kodları

### H* — Hammadde/Malzeme

| Prefix | Açıklama | Örnekler |
|--------|----------|----------|
| H01 | Alüminyum profil | H01 01 25=alt profil 25mm, H01 20 CP0=centro profil, H01 30 124=kutu profil, H01 50 T02=totem dikme |
| H02 | Akrilik/Pleksi | H02 20 02 4=pleksi dökme 4mm, H02 20 02 2=pleksi 2mm |
| H03 | Alüminyum levha | H03 10 00 5=alüminyum levha 5mm |
| H04 | MDF/Lamine levha | H04 02 018=MDF LAM 18mm beyaz |
| H05 | Cıvata/vida/rondela/perçin | H05 11 YSB=cıvata yıldız silindir başlı, H05 22 002=rondela tırtıllı, H05 30 02 M5=perçin somunlu |
| H06 | Tekerlek/ayak | H06 45 001=tekerlek M8 kılavuzlu, H06 04 32=yay (ad) 32lik |
| H07 | Plastik parça | H07 41 001=taban yapışkanlı sistem siyah |
| H08 | Demir profil | |
| H10 | Alüminyum kasa/kutu (kıvrımlı) | H10 PRJ...=proje özel alüminyum kasa |
| H12 | Sac aksam (lazer/taşlama) | H12 01 004=taban sac 4mm lazer |
| H18 | LED/adaptör | H18 20 12V=LED modül, H18 30=adaptör |
| H30 | Kenar bandı | H30 20 022=PVC kenar bandı 22mm beyaz |
| H38 | Askı/ray | H38 94 050=askı plastik ray kanallı |
| H39 | Askı seti | H39 ASK CT2=çelik tel askı seti kromajlı |
| H50 | Paketleme malzeme | H50 64 001=balonlu naylon, H50 92 U60=sünger mavi U60, H50 00 ZFOLD=karton levha z fold |
| H70 | Etiket | |

### F* — İşçilik/Yüzey İşlem

| Prefix | Açıklama | Örnek |
|--------|----------|-------|
| F01 | Toz boyama işçiliği | F01 01 25=toz boyama 25lik profil, F01 90 4=taban sac 4mm |
| F50 | Eloksal/kaplama işçiliği | F50 01 008=eloksal kaplama 25lik alt profil |
| F71 | Folyo uygulama işçiliği | F71 02 M2=folyo uygulama m² |
| F01 PRJ | Proje özel boyama | F01 PRJ 04618=proje boyama işçiliği |

### M18 — Centro Aksesuar

| Kod | Açıklama |
|-----|----------|
| M18 C SİGMA | Centro sigma bağlantı seti |
| M18 C... | Centro bağlantı elemanları |

### RAL/Renk Kodları

| Kod | Açıklama |
|-----|----------|
| R9005 | RAL 9005 — Siyah mat |
| R9016 | RAL 9016 — Beyaz |
| R3020 | RAL 3020 — Kırmızı |
| R6037 | RAL 6037 — Yeşil |
| R5020 | RAL 5020 — Mavi |
| R7022 | RAL 7022 — Gri |
| R7021 | RAL 7021 — Koyu gri |
| R6005 | RAL 6005 — Koyu yeşil |
| R999 | Standart (eloksal/gümüş) |
| MEV1 | Mat eloksal (standart gümüş) |
| BY1 / BY0 | Beyaz (Butil) — beyaz akrilik/pleksi |

### Profil Kod Parçaları

| Parça | Açıklama |
|-------|----------|
| 6100 / 6000 / 3050 | Profil uzunluğu (mm) — 6100mm standart, 6000mm, 3050mm (3mt) |
| PRES | Preslenmiş/kesilmiş profil |
| MEV1 | Mat eloksal v1 (standart gümüş) |
| TIRNAKSIZ | Tırnaksız (snap için) |
| SYE | Siyah mat eloksal |
| SY1 | Siyah (pleksi) |

---

## Boya Kısaltmaları

| Kod | Açıklama |
|-----|----------|
| W | Beyaz (White) |
| BK | Siyah (Black) |
| WP | Su geçirmez (WaterProof) |
| FT | Çift taraflı bant |
| B1 | B1 koruma (cam) |
| PP | Polistiren (PS arkalık) |
| G | Galvaniz |
| FLAT | Düz profil |
| LOCKED | Kilitli |
| SECURITY | Güvenlikli |

---

## Not

Ayrı bir "kod sözlüğü" dosyası yok — kısaltmalar OresQuote motor kodlarından, katalog tablolarından ve BOM Excel'inden çıkarılmıştır.