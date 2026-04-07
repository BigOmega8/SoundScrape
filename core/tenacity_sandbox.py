import random
from tenacity import retry, stop_after_attempt, wait_exponential_jitter, retry_if_exception_type


@retry(stop=stop_after_attempt(3), retry=retry_if_exception_type(ConnectionError), wait=wait_exponential_jitter(initial=1, max=10))
def simulate_flaky_network():
    print("Attempting to connect...")
    if random.random() < 0.7:
        print("💥 Network failed!")
        raise ConnectionError("Dropped packet")
    
    print("✅ Download successful!")
    return True

simulate_flaky_network()