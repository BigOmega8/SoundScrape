from fastapi import FastAPI
from pydantic import BaseModel
from core.scraper import scrape_concurrently
from core.logger import logger

# Initialize the FastAPI application engine
app = FastAPI(title="SoundScrape Engine")

class ScrapeRequest(BaseModel):
    urls: list[str]

# Define the route
@app.get("/ping")
async def ping_server():
    # use custom logger to record event
    logger.info("Ping endpoint was hit. System is breathing")

    # Return the JSON payload
    return {"status": "alive", "message": "SoundScrape is online"}


@app.get('/api/v1/tracks')
async def get_dummy_tracks():
    logger.info("Fetching dummy track list for dummy v1 endpoint")

    mock_db = [
        {
            "id": 1,
            "title": "Numb",
            "artist": "Linkin Park",
            "bpm": 110
        },
        {
            "id": 2,
            "title": "No One Like You",
            "artist": "Scorpions",
            "bpm": 119
        }
    ]

    return mock_db

@app.post('/api/v1/scrape')
def trigger_scraper(payload: ScrapeRequest):
    logger.info("The scraping engine has been initialized")
    url_list = payload.urls
    result_list = scrape_concurrently(url_list)
    return result_list