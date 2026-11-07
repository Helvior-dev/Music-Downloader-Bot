# Telegram Music Downloader Bot — Cancelled

> **Status: Cancelled and unmaintained.** This repository is kept as an archive; it is not an actively developed or supported bot.

## Why development stopped

The bot downloads and processes audio, then uploads the resulting MP3 to Telegram with the Bot API. Telegram's 50 MB upload limit for bots prevents this workflow for tracks whose processed files exceed that limit. This restriction made the project's intended use unreliable, so development was discontinued.

## What the archived code contains

- `aiogram` bot that accepts track or playlist links supported by `yt-dlp`.
- Audio conversion to MP3 using FFmpeg.
- Track progress updates, cover processing, and ID3 metadata embedding.
- An optional username allowlist configured through `ALLOWED_USERS`.

## Local setup

The following instructions are for reviewing or experimenting with the archived source. They do not imply that the project is maintained or that every source website currently works with `yt-dlp`.

1. Install Python 3.10 or newer and FFmpeg.
2. Install the Python packages:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set `BOT_TOKEN` and `ALLOWED_USERS`.
4. Start the bot:

   ```bash
   python bot.py
   ```

Do not commit `.env` or share your bot token.
