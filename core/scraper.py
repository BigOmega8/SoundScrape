import requests
from concurrent.futures import ThreadPoolExecutor
import time

def fetch_url(url: str, timeout: int = 5):
    """This is a worker function. The job of this function is to fetch an URL and return it's response"""
    try:
        response = requests.get(url, timeout=timeout)
        return {
            'url': url,
            'status': response.status_code,
            'success': True 
        }
    except requests.RequestException as e:
        return {
            'url': url,
            'error': str(e),
            'success': False 
        }

def scrape_concurrently(urls: list, max_workers: int = 5):
    """This is the manager function."""
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        results = executor.map(fetch_url, urls)
    
    return list(results)

"""
if __name__ == '__main__':
    test_urls = [
        "https://httpbin.org/delay/2", # Forces a 2-second delay
        "https://httpbin.org/delay/2", # Forces a 2-second delay
        "https://httpbin.org/delay/2"  # Forces a 2-second delay
    ]

    start_time = time.time()
    scrape_concurrently(test_urls, max_workers=3)
    print("Time taken: ", time.time() - start_time)"""

if __name__ == '__main__':
    # We will simulate the delay locally to bypass internet lag
    def fake_worker(task_id):
        time.sleep(2) # Simulates a perfect 2-second task
        return task_id

    start_time = time.time()
    
    # Spin up 3 workers for 3 tasks
    with ThreadPoolExecutor(max_workers=3) as executor:
        results = list(executor.map(fake_worker, [1, 2, 3]))
        
    print("Local Threading Time taken: ", time.time() - start_time)