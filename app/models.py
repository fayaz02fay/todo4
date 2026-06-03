from django.db import models

# Create your models here.
class Task(models.Model):
    task=models.CharField(max_length=200)
    is_complated=models.BooleanField(default=False)