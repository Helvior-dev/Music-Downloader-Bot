# 🎵 Telegram Music Downloader Bot (CANCELLED)

> [!WARNING]  
> **PROJECT CANCELLED:** Due to Google/YouTube's aggressive anti-bot policies, this project is no longer viable for free cloud hosting (such as Render, AWS, GCP, etc.) without complex workarounds.

## 🛑 Why was this cancelled?

YouTube has started aggressively blocking IP addresses belonging to data centers and cloud providers. When the bot attempts to fetch a video or extract music from these IPs using `yt-dlp`, YouTube responds with a mandatory *"Sign in to confirm you're not a bot"* challenge. 

While there are technical workarounds (such as supplying `cookies.txt` from a real Google account, using residential proxies, or PoTokens), they require either spending money or constantly maintaining/updating authentication tokens and burner accounts. 

Since the original goal of this project was to provide a completely free, zero-maintenance, "deploy-and-forget" Telegram bot hosted on Render's free tier, Google's strict anti-bot policies have made this impossible to achieve reliably without compromising on simplicity.

---
*The source code remains in this repository for educational purposes. It features a fully working `asyncio`-based track queuing system, live dynamic Telegram progress bars, `ffmpeg` audio conversion, and ID3v2.3 metadata tagging (with perfect 1:1 square cover art). However, it will not work out-of-the-box on cloud providers without manually providing YouTube authentication cookies.*
