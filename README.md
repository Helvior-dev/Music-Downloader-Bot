# 🎵 Telegram Music Downloader Bot

A simple, lightweight, and fast Telegram bot that downloads music from almost anywhere (YouTube, SoundCloud, etc.) directly to your device. 

Built with Render's free tier in mind: it processes playlists smartly (one track at a time), saving disk space and memory, while making sure you get perfect square cover art and correct ID3 metadata for your music player.

## 🚀 Features

- **Downloads Anything:** Powered by `yt-dlp`. If yt-dlp supports it, this bot can download it.
- **Playlist Friendly:** Sends you tracks one by one from a playlist and cleans up local files immediately. Say goodbye to out-of-storage errors.
- **Perfect Meta:** Crops cover art to a precise 1:1 square (so your music app doesn't squish it) and embeds Title/Artist metadata using `mutagen`.
- **Private Use Only:** Don't want the whole world using your server? Lock it down to specific Telegram usernames.
- **Live Progress:** Shows a beautiful real-time progress bar `[██████░░░░] 60%` directly in the Telegram chat so you know exactly how long you have to wait.
- **Anti-Spam & Global Queue:** Built-in locks ensure that spamming links won't crash the bot, and multiple users' requests are handled fairly.

## 🛠️ Setup & Local Installation

You'll need Python 3.10+ and `ffmpeg` installed on your machine.

1. **Clone the repo:**
   ```bash
   git clone <your-repo-url>
   cd Logovo-Dushnil-Music-Downloader-Bot
   ```

2. **Create a virtual environment (highly recommended):**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On Mac/Linux:
   source venv/bin/activate
   ```

3. **Install the goods:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables:**
   Rename the `.env.example` file to `.env` and fill it out:
   ```env
   BOT_TOKEN=get_this_from_botfather
   ALLOWED_USERS=your_username,your_friends_username
   ```
   *Pro-tip: Just use commas to separate usernames. Don't add the `@` symbol!*

5. **Fire it up:**
   ```bash
   python bot.py
   ```

## ☁️ Deploying to Render (Free Tier)

This bot is fully compatible with Render's free **Web Service** tier! I've included a lightweight dummy web server inside the bot so it passes Render's port health checks, and a `Dockerfile` that installs `ffmpeg` automatically.

1. Go to [Render](https://render.com) and create a new **Web Service**.
2. Connect your GitHub repository.
3. Render will automatically detect the `Dockerfile` and set up the environment.
4. In the Render dashboard, add your Environment Variables:
   - `BOT_TOKEN`: Your Telegram Bot Token
   - `ALLOWED_USERS`: comma-separated usernames (e.g., `admin,user2`)
5. Hit **Deploy** and you're good to go! The bot will run 24/7 (or until free tier hours run out for the month).
