# Gateway Kurulum Workflow (Telegram Örneği)

Bu doküman, Hermes Gateway kurulumunun doğru adımlarını belgelendirir.

## Adımlar

### 1. Bot Oluştur (@BotFather)
Telegram'da @BotFather'a git:
- `/newbot` → bot ismi → kullanıcı adı (örn: `hermes_mu_bot`)
- Token al: `7123456789:AAFxxxxxxx`

### 2. Gateway Setup
```bash
hermes gateway setup
```
İşlem sırası:
1. Platform seç (Telegram = 1)
2. Token'ı yapıştır
3. Boş bırak (open access için)
4. Home channel için Y kabul et
5. Systemd service kurulumu → Y
6. User service → Enter (varsayılan 1)
7. Linger enable → Y
8. Start now → Y

### 3. Kullanıcı ID'sini Kaydet
Telegram'da @userinfobot'a mesaj at → numeric ID al.

### 4. İKİ YERDE izin ver (KRİTİK!)
Setup wizard `allowed_users`ı ayarlıyor ancak `allowed_chats` boş kalıyor.
İkisini de ayarla:

```bash
# config.yaml'da
hermes config set telegram.allowed_users "USER_ID"

# .env'de - BÜTÜN KULLANICILAR İÇİN GEREKLİ
# TELEGRAM_ALLOWED_USERS= yerine direkt değer yaz
sed -i 's/TELEGRAM_ALLOWED_USERS=21/TELEGRAM_ALLOWED_USERS=USER_ID/' ~/.hermes/.env
```

`.env` dosyasında satır şöyle olmalı:
```
TELEGRAM_ALLOWED_USERS=8553000821
```
(not: "21" varsayılan değer, asla bırakma!)

### 5. Gateway Restart
```bash
hermes gateway restart
```

## Sorun Giderme

### "Unauthorized user" hatası
Log kontrol:
```bash
journalctl --user -u hermes-gateway -n 30 --no-pager
```

Eğer log `Unauthorized user: ID (Name) on telegram` diyorsa:
1. `.env` dosyasındaki `TELEGRAM_ALLOWED_USERS` değerini kontrol et
2. Değer "21" kaldıysa `sed` ile düzelt
3. `hermes gateway restart`

### Gateway çöküyor (status=75/TEMPFAIL)
WSL2'de systemd gerekli:
```bash
# /etc/wsl.conf dosyasına ekle
[boot]
systemd=true
```
WSL'yi yeniden başlat: `wsl --shutdown`

### Bot hiç cevap vermiyor
1. Telegram botuna "Start" dedin mi?
2. Log kontrol et
3. `hermes gateway status`

### Terminal kapanınca bot ölüyor (WSL2)
**Kök neden: Linger aktif değil.** Servis çalışıyor ve PPid=206 (systemd) görünüyor ama `loginctl enable-linger` yapılmadıysa terminal oturumu kapandığında systemd tüm user servislerini sonlandırıyor.

**Teşhis:**
```bash
# Linger durumu — boş çıktı = kapalı, Linger=yes = açık
loginctl show-session $(loginctl | grep $(whoami) | awk '{print $1}') | grep Linger

# Bu çalışıyor görünse de aslında linger kapalıysa bot ölür:
systemctl --user status hermes-gateway  # active (running) görürsün

# Ama asıl kontrol:
ps aux | grep -v grep | grep hermes
# PID 262 PPid=206 Ssl → doğru (systemd bağımsız)
# Eğer PPid=pts/X görüyorsanız daemonize olmamış, terminale bağlı.
```

**Çözüm (sudo gerekli):**
```bash
# Windows PowerShell'den çalıştır:
wsl -- sudo loginctl enable-linger ubuntu-user

# Veya WSL içinde (sudo şifresiz değilse):
sudo loginctl enable-linger ubuntu-user
```

**Sonrası:** WSL'i tamamen kapatıp aç:
```powershell
wsl --shutdown
# Sonra WSL'i yeniden aç — bot açık kalacak
```

**NOT:** `/etc/wsl.conf`'da `systemd=true` olmalı (zaten var). Linger açıldıktan sonra gateway gerçekten arka planda çalışır.

### send_message aracı "no home channel set" hatası veriyor
Her zaman hedefi açık belirt:
```
target="telegram:8553000821"  # chat_id ile
```
Ya da home channel ayarla:
```bash
hermes config set TELEGRAM_HOME_CHANNEL "8553000821"
hermes config set TELEGRAM_HOME_CHANNEL_NAME "Murat"
```

## Config ve .env Karşılaştırması

| Ayar | config.yaml | .env |
|------|-------------|------|
| Bot Token | platforms.telegram.* | TELEGRAM_BOT_TOKEN |
| Allowed Users | telegram.allowed_users | TELEGRAM_ALLOWED_USERS |
| Allowed Chats | telegram.allowed_chats | (yok) |

Gateway önce `.env` kontrol eder, sonra `config.yaml`'yı okur.