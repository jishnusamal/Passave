from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Passave(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    website_name = models.CharField(max_length=50)
    website = models.URLField("URL")
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
