# Bulk-Text-uploader
[![Join Telegram](https://img.shields.io/badge/Join-Telegram-2CA5E0?logo=telegram)](https://t.me/Yeh_yaa)

If you face any errors, please DM me on Telegram.
## 🔥 ALL VARIABLES
- **BOT_TOKEN**: Get bot token from @BotFather
- **API_ID**: From my.telegram.org
- **API_HASH**: From my.telegram.org
- **AUTH_USERS**: AUTH_USERS UserId.

## 🥰 FEATURES
- Download & Upload very fast.
- Custom Thumbnail support.
- Support custom file resolution.
- Supports unlimited links in one file.
- Deploy to Heroku + Railway.
- Developer Service 24x7. 🔥

## Deployment
- Deploy To Heroku

## 😍 COMMANDS
- /start: Check if the bot is running.
- /help: Check my working mechanism.
- /cancel: Cancel ongoing processes.
- /restart: ⚠️ Only for Admins.

[![Deploy](https://www.herokucdn.com/deploy/button.svg)](https://heroku.com/deploy?template=https://github.com/SUHAIB-RASHID-DAR/Bulk-Text-uploader/tree/main)

---

## Updated extractor and downloader (fix branch)

Commands:
- `/extract Lecture 1: https://example.org/video.mp4` — creates an uploader-compatible `extracted_links.txt`.
- `/down` — legacy batch downloader now parses title/URL pairs via `text_links.py`.
- `/start` — welcome screen.

Required environment variables: `BOT_TOKEN`, `API_ID`, `API_HASH`.
Optional: `AUTH_USERS` as comma-separated Telegram numeric IDs (set this to restrict /restart).

For Docker: build with `docker build -t bulk-txt .`, run with secrets provided by `--env-file .env` (never commit .env). Image includes ffmpeg and aria2.

Transfer: download the generated TXT from this bot and send it to the UPLOAD-file-txt bot. Telegram bots cannot reliably initiate conversations with other bots, so no automated bot-to-bot forwarding is attempted.

Test: `python -m unittest -v test_text_links.py`. GitHub Actions runs syntax checks and parser tests. Live Telegram uploads and site-specific extractors require deployment testing.

**Security:** Existing Git history contains credentials. Revoke/rotate bot tokens and API credentials before deploying; removing secrets from the current version alone does not remove them from history.
