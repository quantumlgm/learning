from celery import chord

from pipeline import notify_admin, process_single_order


header = [process_single_order.s(oid) for oid in [101, 102, 103]]
callback = notify_admin.s()
chord(header)(callback).delay()