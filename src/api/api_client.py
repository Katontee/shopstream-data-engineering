import requests
import logging
import time

BASE_URL = "https://dummyjson.com"
logger = logging.getLogger(__name__)

class APIClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url
        self.session = requests.Session()

    def get(self, endpoint, params=None, retries=3):
        url = f"{self.base_url}/{endpoint}"
        last_exc = None
        for attempt in range(1, retries + 1):
            try:
                response = self.session.get(url, params=params, timeout=30)
                response.raise_for_status()
                try:
                    return response.json()
                except ValueError as exc:
                    logger.error(f"Malformed JSON from {url}: {exc}")
                    raise
            except requests.exceptions.RequestException as exc:
                last_exc = exc
                logger.error(f"API request failed (attempt {attempt}/{retries}): {exc}")
                if attempt < retries:
                    time.sleep(2 * attempt)
                else:
                    raise
        raise last_exc

    def get_all(self, endpoint, collection):
        skip = 0
        limit = 100
        records = []
        while True:
            response = self.get(endpoint, params={"limit": limit, "skip": skip})
            batch = response.get(collection, [])
            records.extend(batch)
            total = response.get("total", 0)
            skip += len(batch)
            logger.info(f"{endpoint}: fetched {len(records)}/{total}")
            if not batch or skip >= total:
                break
        return records