from django.db import models

# Create your models here.

class Reservation(models.Model):
    user_name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    starttime = models.IntegerField()
    endtime = models.IntegerField()
    resourcesid = models.IntegerField()

    

    def __str__(self):
        return self.resourcesid + ' ' + "booked by" + self.user_name

