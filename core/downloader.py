from tenacity import retry, stop_after_attempt, wait_exponential_jitter, retry_if_exception_type
import yt_dlp
from models import Track

def log_retry_attempt(retry_state):
      print(f"[NETWORK FIREWALL] Download failed. Retrying...attempt {retry_state.attempt_number}")
      
@retry(
    stop=stop_after_attempt(5), 
    wait=wait_exponential_jitter(initial=1, max=5), 
    retry=retry_if_exception_type(yt_dlp.utils.DownloadError), 
    before_sleep=log_retry_attempt
)
def download_audio(track: Track, playlist_name: str='Singles'):
    output_path = "/mnt/d/Music"
    #path_to_ffmpeg = "/home/shuddhasatya/projects/SoundScrape/ffmpeg/bin"
    url = f"https://www.youtube.com/watch?v={track.video_id}"
    ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': f'{output_path}/{playlist_name}/%(title)s.%(ext)s',
            #'ffmpeg_location': path_to_ffmpeg,
            'writethumbnail': True,
            'parse_metadata': [
                ('%(artist)s:%(uploader)s', '%(album_artist)s'), 
                ('%(artist)s:%(uploader)s', '%(artist)s')
            ],
            'cookiefile': 'cookies.txt',
            'postprocessors': [
                {
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192'
                },
                {'key': 'EmbedThumbnail'},
                {'key': 'FFmpegMetadata'},
            ],
            'quiet': False,   
            'no_warnings': False,
            'noprogress': True,
        }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])


"""
old version:
def download_audio(track: Track):
    output_path = "/mnt/d/Music"
    path_to_ffmpeg = "/home/shuddhasatya/projects/SoundScrape/ffmpeg/bin"
    url = f"https://www.youtube.com/watch?v={track.video_id}"
    ydl_opts = {
            'format': 'bestaudio/best',
            'outtmpl': f'{output_path}/%(uploader)s/%(title)s.%(ext)s',
            'ffmpeg_location': path_to_ffmpeg,
            'writethumbnail': True,
            'parse_metadata': [
                ('%(artist)s:%(uploader)s', '%(album_artist)s'), 
                ('%(artist)s:%(uploader)s', '%(artist)s') # Ensure artist is filled too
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
            'quiet': False,   
            'no_warnings': False,
            'noprogress': True,
        }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
    except yt_dlp.utils.DownloadError as e:
        print("Download failed: ", e)

    
"""