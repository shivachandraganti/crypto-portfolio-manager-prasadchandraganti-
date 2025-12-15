import requests
import time

# Simple in-memory cache to reduce repeated CoinGecko calls
_CACHE = {}
_CACHE_TTL = 30.0  # seconds


def _cache_get(key):
    v = _CACHE.get(key)
    if not v:
        return None
    ts, val = v
    if time.time() - ts > _CACHE_TTL:
        try:
            del _CACHE[key]
        except KeyError:
            pass
        return None
    return val


def _cache_set(key, value):
    _CACHE[key] = (time.time(), value)


def get_prices(coins):
    """Fetch prices for a list of coin ids from CoinGecko.

    Returns the JSON mapping (coin -> { 'usd': price }) or {} on failure.
    This function uses a small in-memory cache and retry logic.
    """
    if not coins:
        return {}

    # normalize and build cache key
    ids = ','.join([c.lower().strip() for c in coins])
    cached = _cache_get(ids)
    if cached is not None:
        return cached

    url = f"https://api.coingecko.com/api/v3/simple/price?ids={ids}&vs_currencies=usd"
    # simple retry
    last_exc = None
    for attempt in range(3):
        try:
            resp = requests.get(url, timeout=6)
            if resp.status_code == 200:
                data = resp.json()
                _cache_set(ids, data)
                return data
            last_exc = RuntimeError(f"status {resp.status_code}")
        except Exception as e:
            last_exc = e
        time.sleep(0.4 * (attempt + 1))

    # final fallback: return empty dict
    return {}


def get_price(coin="bitcoin"):
    """Compatibility wrapper for single coin id."""
    data = get_prices([coin])
    return data
