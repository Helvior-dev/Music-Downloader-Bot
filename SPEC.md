# Telegram Music Downloader Bot specification

**Archived.** This describes the historical workflow; it is not a delivery commitment.

| Implemented path | Acceptance if reactivated |
|---|---|
| Accept eligible track/playlist links through aiogram with an optional username allowlist. | Mock Telegram and extraction; allow only configured users when enabled. |
| Convert to MP3 through yt-dlp/FFmpeg, tag metadata and artwork, report progress. | A small permitted fixture decodes, retains expected tags, and returns a size-appropriate result. |

Development stopped because files above the existing 50 MB Telegram bot-upload limit cannot be delivered by this workflow. Sources and dependencies can change; end-to-end service is not guaranteed.
