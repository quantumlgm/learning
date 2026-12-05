from taskiq_aio_pika import AioPikaBroker
from taskiq_redis import RedisAsyncResultBackend

from config import settings


result_backend = RedisAsyncResultBackend(
    redis_url=settings.redis_dsn, 
    result_ex_time=5
)


broker = (
    AioPikaBroker(settings.rabbitmq_dsn)
    .with_result_backend(result_backend)
)