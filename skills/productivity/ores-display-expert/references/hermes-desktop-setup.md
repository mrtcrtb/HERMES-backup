# Hermes Kurulum Durumu — 2026-05-10

## Güncel Durum

**Hermes Desktop silindi** — `C:\Users\mrtcr\AppData\Local\Programs\HermesDesktop-portable-x64\` ve `AppData\Local\hermes\` klasörleri kaldırıldı.

**Şu an sadece Hermes CLI kullanılıyor** (WSL + Telegram entegrasyonu).

---

## CLI Konumları

```
~/.hermes/
├── memories/MEMORY.md       # Kalıcı bellek
├── skills/                  # Skill kütüphanesi
├── sessions/                # Oturum geçmişleri
└── config.yaml              # Yapılandırma

WORK_DIR: /mnt/c/Users/mrtcr/Documents/HERMES
```

---

## Paylaşılan Bilgi Klasörü

```
C:\Users\mrtcr\Documents\HERMES\hermes-memory\
├── ores-memory.md              # ORES tüm bilgiler (v3)
├── ores-display-skill.md       # ORES Display skill (v3)
├── ores-expert-soul.md         # Uzman kişiliği
├── teknik-malzeme-rehberi.md    # Malzeme teknik bilgi (YENİ — 2026-05-10)
├── USER.md                     # Kullanıcı profili
├── notion-ikinci-beyin-icerik.md # Notion içerik planı
└── katalog-to-master-catalog.py # Excel→JSON dönüştürücü
```

**Kural:** Tüm öğrenilen bilgiler `hermes-memory/` klasörüne yazılır — bu tek kaynak.

---

## Telegram Entegrasyonu

- Telegram: @HermesMu (Murat Uçar, ID: 8553000821)
- CLI Hermes Telegram'a bağlı — her yerden mesajla erişilebilir
- Terminal/CLI gerekmiyor

---

## Notion İkinci Beyin

https://muuai.notion.site/Hermes-35b6a6a032a781a48e03d951cb87633d

---

## Eski Kurulum (Silindi)

Eski Hermes Desktop konumları (artık yok):
- `C:\Users\mrtcr\AppData\Local\Programs\HermesDesktop-portable-x64\`
- `C:\Users\mrtcr\AppData\Local\hermes\`

---