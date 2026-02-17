from django.db import models

class PlantQR(models.Model):
    batch = models.CharField(max_length=50)
    group = models.CharField(max_length=50)
    plant_name = models.CharField(max_length=100)
    description = models.TextField()
    students = models.TextField()   
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.plant_name