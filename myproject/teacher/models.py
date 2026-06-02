from django.db import models

# Create your models here.

class Teacher(models.Model):
    name = models.CharField(max_length=50)
    subject = models.CharField(max_length=50)
    # email = models.CharField(max_length=50)
    age = models.IntegerField()
    salary = models.IntegerField()

    def __str__(self):
        return f"{self.name} - {self.subject} - {self.age} - {self.salary}"
    