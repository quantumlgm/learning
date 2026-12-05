

from broker import broker


@broker.task(queue_name="default_orders")
async def default_handle():
    pass


@broker.task(queue_name="premium_orders")
async def premium_handle():
    pass


