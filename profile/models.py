from django.db import models

class Profile(models.Model):
    skin_tone = models.CharField(max_length=50)
    skin_type = models.CharField(max_length=50)
    body_type = models.CharField(max_length=50)
    gender = models.CharField(max_length=20)
    location = models.CharField(max_length=100)

    def __str__(self):
        return self.gender# Create your models here.
