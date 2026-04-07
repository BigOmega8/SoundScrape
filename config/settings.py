import os

# --- PATHS ---
# Adjust these if your folders are different
FFMPEG_BINARY_PATH = r'E:\Python\PROJECTS\SoundScrape\ffmpeg\bin'
DEFAULT_DOWNLOAD_PATH = r'D:\Music'

# --- DOWNLOADER CONFIGURATION ---
YT_DLP_OPTS = {
    'format': 'bestaudio/best',
    'ffmpeg_location': FFMPEG_BINARY_PATH,
    'outtmpl': f'{DEFAULT_DOWNLOAD_PATH}/%(uploader)s/%(album|playlist_title|Unknown Album)s/%(title)s.%(ext)s',
    'writethumbnail': True,
    'quiet': True,
    'no_warnings': True,
    'noprogress': True, # We handle progress bars manually in main.py
    'parse_metadata': [
        ('uploaddate', 'date'),
        ('artist:uploader', 'album_artist'), 
        ('artist:uploader', 'artist')
    ],
    'postprocessors': [
        {
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192'
        },
        {'key': 'EmbedThumbnail'},
        {'key': 'FFmpegMetadata'},
    ],
}