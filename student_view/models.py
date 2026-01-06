from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class student(models.Model):
    user=models.OneToOneField(User, on_delete=models.CASCADE)
    roll_no=models.CharField(max_length=20, unique=True)
    student_class = models.CharField(max_length=50)
    section = models.CharField(max_length=10)

    def __str__(self):
        return self.roll_no