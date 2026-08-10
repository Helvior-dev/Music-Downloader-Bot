# Music Downloader Bot

A Telegram bot designed to download single tracks and playlists from various platforms (like YouTube and SoundCloud). The bot processes playlists sequentially, downloading, sending, and deleting one track at a time to ensure minimal disk space usage. This makes it perfect for hosting on free tiers like Render.

## Features
- **Platform Support**: Uses `yt-dlp` to download from almost any platform.
- **Playlist Handling**: Processes playlists track-by-track instead of downloading everything at once, saving local storage.
- **Audio Processing**: Embeds 1:1 perfect square cover art and metadata into the MP3 file.
- **Access Control**: Restricted to specific Telegram users via `.env` configuration.

## Requirements
- Python 3.10+
- FFmpeg (Required for audio extraction and cover embedding)

## Local Setup

1. **Clone or download this repository**
   Navigate to the project folder in your terminal.

2. **Create a Virtual Environment**
   It's highly recommended to use a virtual environment to manage dependencies:
   ```bash
   python -m venv venv
   ```

3. **Activate the Virtual Environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   With the virtual environment active, install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure Environment Variables**
   - Rename `.env.example` to `.env`
   - Open `.env` and fill in your details:
     ```env
     BOT_TOKEN=your_telegram_bot_token
     ALLOWED_USERS=vl4dys1av,demencox
     ```
     *(Note: Do not include the `@` symbol in the ALLOWED_USERS list).*

6. **Run the Bot**
   ```bash
   python bot.py
   ```

## Deploying to Render (Free Tier)

Render's free tier provides a great environment for this bot. Since `yt-dlp` requires `FFmpeg`, we use a `Dockerfile` for deployment.

1. Create a new **Background Worker** on Render (this avoids the port-binding requirements of Web Services).
2. Connect your GitHub repository (or upload your code).
3. Under the **Environment** settings, Render should automatically detect the `Dockerfile`.
4. Add your Environment Variables:
   - `BOT_TOKEN`: Your Telegram Bot Token
   - `ALLOWED_USERS`: comma-separated list of usernames (e.g., `vl4dys1av,demencox`)
5. Click **Deploy**. Render will build the Docker image (which includes FFmpeg) and start the bot.
