import redis

# Redis client used for caching responses (e.g. restaurant list) to reduce DB load.
# Hydration happens lazily when a route is accessed and caching expires/is missing.
# Invalidation happens automatically on expiration or manually on write actions.
redis_client = redis.Redis(host="localhost", port=6379, db=0)