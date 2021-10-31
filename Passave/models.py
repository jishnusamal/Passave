from django.db import models

class Passave(models.Model):
    website_name = models.CharField(max_length=50)
    website = models.CharField(max_length=100)
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=20)
