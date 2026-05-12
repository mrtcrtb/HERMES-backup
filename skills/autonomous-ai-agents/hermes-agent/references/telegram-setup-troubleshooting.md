# Telegram Gateway Setup — Session Log

## User
Muu (Murti), 52, Oresdisplay — hates terminal, wants GUI/external interface.

## Goal
Set up Hermes on Telegram so user can chat without touching terminal.

## Session Sequence (May 8, 2026)

### Attempt 1: Interactive wizard via piped input
```bash
echo -e "1\nTOKEN\n21\nY\n" | hermes gateway setup
```
Result: Wizard hung at "Telegram allowlist configured — only listed users can use the bot" prompt. Piped input doesn't work with this wizard.

### Attempt 2: Config set via hermes config
```bash
hermes config set telegram.allowed_users "8553000821"
```
Result: Saved to `~/.hermes/config.yaml` only. Gateway still said "Unauthorized user: 8553000821 (Murat Uçar) on telegram"

### Discovery
Gateway reads `TELEGRAM_ALLOWED_USERS` from `~/.hermes/.env`, NOT from `config.yaml`.
```
# Found in .env:
TELEGRAM_BOT_TOKEN=844924...hYG0
TELEGRAM_ALLOWED_USERS=21    ← WRONG! User ID is 8553000821
```
The setup wizard had written `21` (the menu selection number) instead of the user ID.

### Fix Applied
```bash
sed -i 's/TELEGRAM_ALLOWED_USERS=21/TELEGRAM_ALLOWED_USERS=8553000821/' ~/.hermes/.env
hermes gateway restart
```

### Bot Name
- `@HermesMuubot` (user tried HermesMu first which didn't work)

### Result
Bot connected successfully. User can send messages via Telegram.

## Key Lesson
**The `hermes gateway setup` wizard is unreliable** — it saves wrong values to `.env` (e.g., menu selection `21` instead of actual user ID). The proper approach:

1. Get bot token from @BotFather
2. Get user ID from @userinfobot  
3. Manually edit `~/.hermes/.env`:
   ```
   TELEGRAM_BOT_TOKEN=<token>
   TELEGRAM_ALLOWED_USERS=<user_id>
   ```
4. Run `hermes gateway setup` to install the service (just pick Telegram and Done, skip config)
5. `hermes gateway restart`

## Memory Provider Issue
User noted bot "doesn't remember previous conversations." This is a separate issue — built-in memory is session-scoped only. Needs Honcho or similar memory plugin for cross-session persistence. Setup was started but not completed during this session (requires app.honcho.dev API key).
