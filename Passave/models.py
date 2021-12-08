from django.db import models


class Passave(models.Model):
    website_name = models.CharField(max_length=50)
    website = models.URLField()
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
