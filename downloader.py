import os
import asyncio
import yt_dlp
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC, TIT2, TPE1, error
from PIL import Image
import uuid
import re
from yt_dlp.networking.impersonate import ImpersonateTarget

class ProgressTracker:
    def __init__(self):
        self.percent = 0.0
        self.speed = "0B/s"
        self.eta = "00:00"
        self.status = "starting"
        self.title = "Unknown"

    def hook(self, d):
        try:
            if d['status'] == 'downloading':
                self.status = 'downloading'
                
                total = d.get('total_bytes') or d.get('total_bytes_estimate', 0)
                downloaded = d.get('downloaded_bytes', 0)
                
                if total > 0:
                    self.percent = round((downloaded / total) * 100, 1)
                    
                speed_str = d.get('_speed_str', '0B/s')
                if speed_str:
                    self.speed = re.sub(r'\x1b\[[0-9;]*m', '', str(speed_str)).strip()
                    
                eta_str = d.get('_eta_str', '00:00')
                if eta_str:
                    self.eta = re.sub(r'\x1b\[[0-9;]*m', '', str(eta_str)).strip()
                    
            elif d['status'] == 'finished':
                self.status = 'processing'
        except Exception as e:
            print(f"Hook error: {e}")

def crop_to_square(image_path: str) -> str:
    """Crops an image to a perfect 1:1 square from the center."""
    try:
        img = Image.open(image_path)
        width, height = img.size
        
        # Calculate the size of the square
        new_size = min(width, height)
        
        # Calculate coordinates for the center crop
        left = (width - new_size) / 2
        top = (height - new_size) / 2
        right = (width + new_size) / 2
        bottom = (height + new_size) / 2
        
        # Crop the image
        img_cropped = img.crop((left, top, right, bottom))
        
        # Convert to RGB (in case it's RGBA or P) and save as JPEG
        img_cropped = img_cropped.convert("RGB")
        square_path = f"{os.path.splitext(image_path)[0]}_square.jpg"
        img_cropped.save(square_path, "JPEG")
        
        return square_path
    except Exception as e:
        print(f"Error cropping image: {e}")
        return image_path

def add_metadata_and_cover(mp3_path: str, cover_path: str, title: str, artist: str):
    """Embeds the 1:1 cover and metadata into the MP3 file."""
    try:
        audio = MP3(mp3_path, ID3=ID3)
        
        # Add ID3 tag if it doesn't exist
        try:
            audio.add_tags()
        except error:
            pass
            
        # Add Title and Artist
        if title:
            audio.tags.add(TIT2(encoding=3, text=title))
        if artist:
            audio.tags.add(TPE1(encoding=3, text=artist))
            
        # Add Cover
        if os.path.exists(cover_path):
            with open(cover_path, 'rb') as albumart:
                audio.tags.add(
                    APIC(
                        encoding=3,  # 3 is for utf-8
                        mime='image/jpeg',  # image/jpeg or image/png
                        type=3,  # 3 is for the cover image
                        desc=u'Cover',
                        data=albumart.read()
                    )
                )
        audio.save(v2_version=3)
    except Exception as e:
        print(f"Error adding metadata: {e}")

async def get_playlist_items(url: str) -> list[dict]:
    """
    Extracts items from a URL (playlist or single track).
    Returns a list of dictionaries with 'url', 'title'.
    """
    ydl_opts = {
        'extract_flat': 'in_playlist',
        'quiet': True,
        'no_warnings': True,
        'impersonate': ImpersonateTarget(client='chrome'),
    }
    
    def extract():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            return ydl.extract_info(url, download=False)
            
    info = await asyncio.to_thread(extract)
    
    if not info:
        return []
        
    if 'entries' in info:
        # It's a playlist
        items = []
        for entry in info['entries']:
            if entry.get('url'):
                 # Sometimes yt-dlp returns full URLs, sometimes just IDs for YouTube
                entry_url = entry.get('url')
                if not entry_url.startswith('http'):
                    entry_url = f"https://www.youtube.com/watch?v={entry.get('id')}"
                items.append({
                    'url': entry_url,
                    'title': entry.get('title', 'Unknown Title')
                })
        return items
    else:
        # Single track
        entry_url = info.get('webpage_url', url)
        return [{
            'url': entry_url,
            'title': info.get('title', 'Unknown Title')
        }]

async def download_track(url: str, tracker: ProgressTracker = None) -> dict:
    """
    Downloads a single track, processes cover, embeds metadata.
    Returns a dict with path and info.
    """
    unique_id = str(uuid.uuid4())
    temp_dir = "temp_downloads"
    os.makedirs(temp_dir, exist_ok=True)
    
    base_path = os.path.join(temp_dir, unique_id)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': f'{base_path}.%(ext)s',
        'writethumbnail': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'quiet': True,
        'no_warnings': True,
        'impersonate': ImpersonateTarget(client='chrome'),
    }
    
    if tracker:
        ydl_opts['progress_hooks'] = [tracker.hook]
    
    def download():
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            return info
            
    info = await asyncio.to_thread(download)
    
    mp3_path = f"{base_path}.mp3"
    
    # Try to find the downloaded thumbnail (can be .jpg, .webp, etc.)
    thumbnail_path = None
    for ext in ['jpg', 'webp', 'png']:
        possible_path = f"{base_path}.{ext}"
        if os.path.exists(possible_path):
            thumbnail_path = possible_path
            break
            
    cover_path = None
    if thumbnail_path:
        cover_path = crop_to_square(thumbnail_path)
    
    title = info.get('title', 'Unknown Title')
    artist = info.get('uploader', info.get('artist', 'Unknown Artist'))
    
    add_metadata_and_cover(mp3_path, cover_path if cover_path else '', title, artist)
    
    # Cleanup original non-square thumbnail
    if thumbnail_path and os.path.exists(thumbnail_path):
        try: os.remove(thumbnail_path)
        except: pass
        
    # Cleanup square thumbnail
    if cover_path and os.path.exists(cover_path) and cover_path != thumbnail_path:
        try: os.remove(cover_path)
        except: pass
        
    return {
        'mp3_path': mp3_path,
        'title': title,
        'artist': artist,
        'duration': info.get('duration', 0)
    }
