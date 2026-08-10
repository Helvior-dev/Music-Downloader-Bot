import os
import re
import asyncio
from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, FSInputFile
from downloader import get_playlist_items, download_track, ProgressTracker

router = Router()
global_download_lock = asyncio.Lock()
active_users = set()

def sanitize_filename(name: str) -> str:
    return re.sub(r'[\\/*?:"<>|]', "", name)

URL_PATTERN = re.compile(r'https?://[^\s]+')

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "👋 Welcome! I am a Music Downloader Bot.\n\n"
        "Send me a link to a track or a playlist (YouTube, SoundCloud, etc.), and I will download the music for you with a square cover and proper metadata."
    )

@router.message(F.text)
async def handle_text(message: Message):
    user_id = message.from_user.id
    if user_id in active_users:
        await message.answer("⚠️ You already have a download in progress. Please wait for it to finish to avoid spam.")
        return
        
    text = message.text
    
    # Check if there is a URL in the text
    match = URL_PATTERN.search(text)
    if not match:
        await message.answer("Please send a valid URL (link) to a track or playlist.")
        return
        
    url = match.group(0)
    
    active_users.add(user_id)
    try:
        status_msg = await message.answer("Link accepted, analyzing...")
        
        try:
            items = await get_playlist_items(url)
        except Exception as e:
            await status_msg.edit_text(f"❌ Failed to extract info from the link.\nError: {e}")
            return
            
        if not items:
            await status_msg.edit_text("❌ No playable items found at this link.")
            return
            
        is_playlist = len(items) > 1
        
        if is_playlist:
            await status_msg.edit_text(f"🎵 Found a playlist with {len(items)} tracks. Starting to download them one by one...")
        else:
            await status_msg.edit_text(f"🎵 Found track. Starting download...")
            
        for index, item in enumerate(items, start=1):
            item_url = item['url']
            item_title = item['title']
            
            async with global_download_lock:
                prefix_text = f"({index}/{len(items)}) " if is_playlist else ""
                progress_text = f"⏳ Starting download: {prefix_text}{item_title}"
                try:
                    await status_msg.edit_text(progress_text)
                except:
                    status_msg = await message.answer(progress_text)
                    
                try:
                    tracker = ProgressTracker()
                    download_task = asyncio.create_task(download_track(item_url, tracker))
                    
                    import time
                    last_text = ""
                    last_edit_time = 0
                    while not download_task.done():
                        current_time = time.time()
                        if current_time - last_edit_time >= 2.5:
                            if tracker.status == 'downloading':
                                filled = int((tracker.percent / 100) * 10)
                                bar = '█' * filled + '░' * (10 - filled)
                                msg_text = f"⏳ Downloading: {prefix_text}{item_title}\n\n[{bar}] {tracker.percent}%\nSpeed: {tracker.speed} | ETA: {tracker.eta}"
                                if msg_text != last_text:
                                    try:
                                        await status_msg.edit_text(msg_text)
                                        last_text = msg_text
                                        last_edit_time = current_time
                                    except Exception:
                                        pass
                            elif tracker.status == 'processing':
                                msg_text = f"⚙️ Processing cover and metadata: {prefix_text}{item_title}..."
                                if msg_text != last_text:
                                    try:
                                        await status_msg.edit_text(msg_text)
                                        last_text = msg_text
                                        last_edit_time = current_time
                                    except Exception:
                                        pass
                        await asyncio.sleep(0.5)
                        
                    download_info = await download_task
                    
                    mp3_path = download_info['mp3_path']
                    
                    await status_msg.edit_text(f"📤 Uploading {prefix_text}: {download_info['title']}...")
                    
                    safe_name = sanitize_filename(f"{download_info['artist']} - {download_info['title']}.mp3")
                    audio_file = FSInputFile(mp3_path, filename=safe_name)
                    
                    await message.answer_audio(
                        audio=audio_file,
                        title=download_info['title'],
                        performer=download_info['artist'],
                        duration=download_info.get('duration', 0)
                    )
                    
                    # Delete the file immediately after sending to save space
                    if os.path.exists(mp3_path):
                        os.remove(mp3_path)
                        
                except Exception as e:
                    await message.answer(f"❌ Failed to process track '{item_title}'.\nError: {e}")
                
        await status_msg.edit_text("✅ All done!" if is_playlist else "✅ Track downloaded successfully!")
    finally:
        active_users.discard(user_id)
