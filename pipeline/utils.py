
import functools
import hashlib
import json
import logging
import time

logger = logging.getLogger(__name__)


def log_model_call(model, prompt=None, response=None, **metadata):
    """Log an AI model invocation without exposing full prompt contents."""
    logger.info(
        "Model call | model=%s | metadata=%s",
        model,
        metadata
    )


def cache_key(*args, **kwargs):
    """Generate a deterministic SHA256 cache key."""
    payload = {
        "args": args,
        "kwargs": kwargs,
    }

    serialized = json.dumps(
        payload,
        sort_keys=True,
        default=str
    )

    return hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()


def retry(max_attempts=3, backoff=2):
    """Retry a function after failures using exponential backoff."""

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    if attempt == max_attempts:
                        logger.exception(
                            "%s failed after %s attempts",
                            func.__name__,
                            max_attempts
                        )
                        raise

                    delay = backoff ** (attempt - 1)

                    logger.warning(
                        "%s failed (attempt %s/%s). "
                        "Retrying in %s seconds...",
                        func.__name__,
                        attempt,
                        max_attempts,
                        delay
                    )

                    time.sleep(delay)

        return wrapper

    return decorator
