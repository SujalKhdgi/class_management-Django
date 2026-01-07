from django.db import models
from teacher_view.models import Teacher
from student_view.models import Student

class Subject(models.Model):
    name = models.CharField(max_length=50)
    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='subjects'
    )

    def __str__(self):
        return self.name



class Marks(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='marks')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='marks')
    marks_obtained = models.FloatField()

    def __str__(self):
        return f"{self.student.roll_no} - {self.subject.name} : {self.marks_obtained}"


class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='attendance')
    date = models.DateField(auto_now_add=True)
    present = models.BooleanField(default=True)

    def __str__(self):
        status = "Present" if self.present else "Absent"
        return f"{self.student.roll_no} - {self.subject.name} : {status} ({self.date})"
