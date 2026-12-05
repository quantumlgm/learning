from celery import chord

from app import celery_app


@celery_app.task
def process_single_order(order_id):
    return {
        "order_id": "processed"
    }


@celery_app.task
def notify_admin(results: list):
    print(f"ВСЕ ЗАКАЗЫ ОБРАБОТАНЫ: {results}")