from django.contrib.auth.models import AbstractUser
# Create your models here.
from django.db import models
class User(AbstractUser):
    is_subscribed = models.BooleanField(default=False)
    ...