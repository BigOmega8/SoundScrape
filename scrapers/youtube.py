import yt_dlp
from yt_dlp.utils import DownloadError
from config.settings import YT_DLP_OPTS
from core.logger import setup_logger

class YouTubeScraper:
    def __init__(self):
        self.logger = setup_logger(name="YouTubeScraper")

    def get_metadata(self, url: str):
        """ Returns: (title, list_of_urls) """
        meta_opts = {'extract_flat': True, 'quiet': True, 'ignoreerrors': True}
        self.logger.info(f"Fetching metadata for: {url}")
        
        with yt_dlp.YoutubeDL(meta_opts) as ydl:
            try:
                info = ydl.extract_info(url, download=False)
            except Exception as e:
                self.logger.error(f"Metadata fetch failed: {e}")
                return None, []

            if 'entries' in info:
                title = info.get('title', 'Unknown Playlist')
                urls = [entry['url'] for entry in info['entries'] if entry.get('url')]
                self.logger.info(f"Playlist '{title}' found with {len(urls)} videos.")
                return title, urls
            else:
                title = info.get('title', 'Unknown Video')
                web_url = info.get('webpage_url', url)
                self.logger.info(f"Single video '{title}' found.")
                return title, [web_url]

    def download_track(self, url: str, save_folder: str):
        """
        Downloads a single track to the specific save_folder.
        """
        if not url: return False

        try:
            # Create a localized copy of options
            opts = YT_DLP_OPTS.copy()
            
            # THE FIX: Tell yt-dlp to save in the specific folder
            opts['paths'] = {'home': save_folder}

            with yt_dlp.YoutubeDL(opts) as ydl:
                ydl.download([url])
            return True
            
        except DownloadError as e:
            self.logger.error(f"Download failed for {url}: {e}")
            return False
        except Exception as e:
            self.logger.exception(f"Unexpected error on {url}")
            return False