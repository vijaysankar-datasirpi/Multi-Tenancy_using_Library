from django.db import models

class students(models.Model):
    name=models.CharField(max_length=25)
    age=models.IntegerField()

    class Meta:
        db_table='students'