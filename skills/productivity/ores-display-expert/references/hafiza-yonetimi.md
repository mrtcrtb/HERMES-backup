# Hafıza Yönetimi — Memory Management

> Tarih: 2026-05-10
> Kaynak: Oturum deneyimi

---

## Memory Char Limit Ayarlama

Config'de `memory.memory_char_limit` ve `memory.user_char_limit` ayarlanabilir:

```bash
hermes config set memory.memory_char_limit 5000
hermes config set memory.user_char_limit 3000
```

**Mevcut değerler (2026-05-10):**
| Ayar | Eski | Yeni |
|------|------|------|
| `memory.memory_char_limit` | 2,200 | 5,000 |
| `memory.user_char_limit` | 1,375 | 3,000 |

**Not:** Değişiklik yeni oturumlarda geçerli olur. Mevcut oturum cache etkisi olabilir.

---

## Memory Temizlik Stratejisi

### Sorun: Hafıza %99 dolu

Detaylı bilgiler hafızada kayıtlıydı → hafıza doldu, yeni bilgi eklenemez oldu.

### Çözüm: Dosya Referans + Kompakt Hafıza

**Kural:**
- Hafıza = kısa komut/notlar + dosya referansları
- Detaylı bilgi = `hermes-memory/` klasöründeki dosyalar

**Önceki (kötü):**
```
## OresQuote Motorlar (oresquote-mobile-v1.19)
5 motor: tekstilbot.ts(4varyant), framebot.ts, llbs.ts, magnet.ts, apano.ts
Kaskad taban: tekstilbot/magnet/apano=hamMaliyet( fire sonrası toplam), framebot/llbs=rawTotal
Çarpan: katalog×1.5991 (f%3/GG%8/K%25), OQ×1.9734 (f%4-5/GG%10/K%50)
Kaynak: /HERMES/fiyat-listesi/oresquote-mobile-v1.19-claude-code-ready/
```

**Sonra (iyi):**
```
## OresQuote Motorlar
Detaylı bilgi → ores-memory.md dosyasına bak
```

### Temizlik Adımları

1. Hafızayı kontrol et: `%XX — X/2,200 chars` çıktısına bak
2. Tekrar eden girişleri kaldır
3. Detaylı açıklamaları dosya referansına dönüştür
4. Hafıza hedefi: %50 altında tut (yeni bilgi için boşluk)

---

## hermes-memory Klasörü Yapısı

```
/mnt/c/Users/mrtcr/Documents/HERMES/hermes-memory/
├── ores-memory.md              → OresQuote motorlar, BOM, fiyat sorgulama
├── teknik-malzeme-rehberi.md   → Alüminyum, LED, arkalık, ön koruma, B1/WP
├── ores-display-skill.md       → ORES Display skill
├── USER.md                     → Kullanıcı profili (tercihler, kısıtlamalar)
├── katalog-to-master-catalog.py → Excel → JSON dönüştürme betiği
└── to-delete/                  → Silinecek dosyalar (kullanıcı siler)
```

**Dosya silme kuralı:** Asla doğrudan silme. `to-delete/` klasörüne taşı, kullanıcı kendi siler.

---

## OpenRouter Model Ekleme (2026-05-10)

```bash
# 1. API key ekle
echo "OPENROUTER_API_KEY=sk-or-v1-BURAYA_KEY" >> ~/.hermes/.env

# 2. Model ayarla
hermes config set model.provider openrouter
hermes config set model.default "openrouter/owl-alpha"
```

**Test:**
```bash
hermes chat -q "test" --provider openrouter
```

**Model değiştirme:**
- Mevcut oturumda: `/model MiniMax-M2.7`
- Kalıcı: `hermes config set model.default "MiniMax-M2.7"`

---

## Gereksiz Dosyaları Temizleme

**to-delete klasörüne taşıma:**
```bash
mv "/mnt/c/Users/mrtcr/Documents/HERMES/hermes-memory/ores-expert-soul.md" \
   "/mnt/c/Users/mrtcr/Documents/HERMES/to-delete/"
```

**Kontrol edilecek klasörler:**
- `hermes-memory/` — skill dosyaları, gereksiz kopyalar
- `to-delete/` — zaten silinmeyi bekleyen dosyalar
