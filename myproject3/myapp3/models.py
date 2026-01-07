from django.db import models

# Create your models here.
class Place(models.Model):
    name=models.CharField(max_length=100)
    img=models.ImageField(upload_to='pics')
    desc=models.TextField()

class Team(models.Model):
    img=models.ImageField(upload_to='pics')
    name=models.CharField(max_length=100)
    desc=models.TextField()

    def _str_(self):
       return self.name
