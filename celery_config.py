import os
from functools import lru_cache
from celery import Celery
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

"""
Configuration for Celery.
"""


def get_redis_url():
    """
    Get the Redis URL for Celery configuration.
    Returns:
        str: The Redis URL.
    """
    redis_url = os.getenv("REDIS_URL")
    print("redis_url", redis_url)
    if redis_url:
        if redis_url.startswith("rediss://"):
            params = [
                "ssl_cert_reqs=none",
                "socket_timeout=60",
                "socket_connect_timeout=60",
            ]
            if "?" in redis_url:
                redis_url += "&" + "&".join(params)
            else:
                redis_url += "?" + "&".join(params)
        return redis_url

    if os.getenv("LOCAL_DEVELOPMENT") == 1:
        return "redis://localhost:6379/0"

    redis_host = f"{os.getenv('PROJECT_NAME')}_redis"
    return f"redis://{redis_host}:6379/0"


@lru_cache
def get_celery_config():
    """
    Get the Celery configuration.
    Returns:
        dict: The Celery configuration.
    """
    redis_url = get_redis_url()
    print("redis_url", redis_url)
    ssl_options = {
        "ssl_cert_reqs": None,
        "ssl_ca_certs": None,
        "ssl_certfile": None,
        "ssl_keyfile": None,
    }

    broker_transport_options = {
        "visibility_timeout": 3600,
        "socket_timeout": 60,
        "socket_connect_timeout": 60,
        "socket_keepalive": True,
        "retry_on_timeout": True,
        "max_retries": 5,
        "max_connections": 20,
    }

    return {
        "broker_url": redis_url,
        "result_backend": redis_url,
        "task_serializer": "json",
        "accept_content": ["json"],
        "result_serializer": "json",
        "enable_utc": True,
        "broker_connection_retry_on_startup": True,
        "broker_connection_timeout": 60,
        "broker_connection_max_retries": 5,
        "broker_use_ssl": ssl_options if redis_url.startswith("rediss://") else None,
        "redis_backend_use_ssl": ssl_options
        if redis_url.startswith("rediss://")
        else None,
        "broker_transport_options": broker_transport_options,
        "redis_socket_timeout": 60,
        "redis_socket_connect_timeout": 60,
        "redis_retry_on_timeout": True,
        "redis_max_retries": 5,
        "worker_max_tasks_per_child": 10,
        "worker_max_memory_per_child": 200000,
        "worker_prefetch_multiplier": 1,
        "task_time_limit": 1800,
        "task_soft_time_limit": 1500,
        "broker_pool_limit": 10,
        "redis_max_connections": 20,
    }


print(get_celery_config())


celery_app = Celery("tasks")
celery_app.config_from_object(get_celery_config())
