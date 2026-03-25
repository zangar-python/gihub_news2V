# from django.apps import AppConfig


# class App1Config(AppConfig):
    # name = 'apps.app1'


from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_periodic_tasks(sender, **kwargs):
    from django_celery_beat.models import CrontabSchedule, PeriodicTask
    import json
    
    schedule, _ = CrontabSchedule.objects.get_or_create(
        minute='0',
        hour='0,6,12,18',
        day_of_week='*',
        day_of_month='*',
        month_of_year='*',
        timezone='UTC'
    )
    PeriodicTask.objects.get_or_create(
        name='Update news every day at 0,6,12,18',
        task='apps.app1.tasks.update_news',
        crontab=schedule,
        defaults={'enabled': True}
    )

class App1Config(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.app1'
    

    def ready(self):
        post_migrate.connect(create_periodic_tasks, sender=self)