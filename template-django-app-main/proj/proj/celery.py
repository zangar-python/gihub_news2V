
from celery import Celery
from celery.schedules import crontab
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE","proj.settings")

app = Celery(
    "proj",                 
)

app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()


# app.conf.beat_schedule = {
#     "update-news":{
#         "task":"apps.app1.tasks.update_news",
#         "schedule":crontab(hour="0,6,12,18",minute=0)
#     },
#     "delete-old-data":{
#         "task":"apps.app1.tasks.delete_old_data",
#         "schedule":crontab(hour=6,minute=0)
#     }
# }