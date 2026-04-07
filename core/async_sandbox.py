import asyncio
from models import Track 

async def mock_download(track_id, sem):
    async with sem:
        print(f"--> Downloading track {track_id}")
        await asyncio.sleep(2)
        print(f"Completed track {track_id}")

async def main():
    sem = asyncio.Semaphore(3)
    track_ids = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    await asyncio.gather(*(mock_download(track_ids[i], sem) for i in range(10)))

if __name__ == '__main__':
    asyncio.run(main())