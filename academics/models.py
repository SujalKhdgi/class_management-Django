from django.db import models
from teacher_view.models import teacher
from student_view.models import student

class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)
    teacher = models.ForeignKey(teacher, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return self.name

class Attendance(models.Model):
    student = models.ForeignKey(student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    date = models.DateField()
    is_present = models.BooleanField(default=True)

    class Meta:
        unique_together = ('student', 'subject', 'date')

class Marks(models.Model):
    student = models.ForeignKey(student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=100)
    marks_obtained = models.FloatField()
    max_marks = models.FloatField(default=100)