from scraper_test import extract_values, get_playlist_data
from models import Track
from downloader import download_audio
import re, json
import asyncio

def sanitize_filename(name: str) -> str:
    pattern = r'[<>:"/\\|?*]'
    return re.sub(pattern, '', name).strip()

async def process_track(track, playlist_title, sem):
    async with sem:
        try:
            print(f"[THREAD START] Initiating: {track.video_title}")
            await asyncio.to_thread(download_audio, track, playlist_title)
            print()
            print(f"[THREAD COMPLETE] Finished: {track.video_title}")
        except Exception as e:
            print(f"[THREAD FAILED] Track: {track.video_title} | Error: {e}")

async def main():
    playlist_url = "https://www.youtube.com/playlist?list=PLVJuNRWiRPq5YyFdptsBSfHLma9ur1gIb"
    playlist_data = get_playlist_data(playlist_url)
    
    playlist_header_res = list(extract_values(playlist_data, "microformatDataRenderer"))

    if playlist_header_res:
        playlist_title = playlist_header_res[0]['title']
        playlist_title = sanitize_filename(playlist_title)
    else:
        playlist_title = "Unknown_Playlist" 
    
    results = extract_values(playlist_data, "playlistVideoRenderer")
    playlist_tracks = []

    for result in results:
        title_block = result.get('title')
        title = title_block['runs'][0]['text']
        vid_id = result.get('videoId')
        track_obj = Track(vid_id, sanitize_filename(title))
        playlist_tracks.append(track_obj)

    print(f"[SYSTEM] Target Folder Locked: {playlist_title}")
    print(f"[SYSTEM] Found {len(playlist_tracks)} tracks. Engaging Downloader...")
    
    sem = asyncio.Semaphore(4)

    tasks = [process_track(track, playlist_title, sem) for track in playlist_tracks]
    await asyncio.gather(*tasks)

if __name__ == '__main__':
    asyncio.run(main())