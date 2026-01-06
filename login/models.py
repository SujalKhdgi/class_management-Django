from django.contrib.auth.models import User
from django.db import models
from django import forms

# Create your models here.
class profile(models.Model):
    ROLL_CHOICES=(
        ('teacher','teacher'),
        ('student','student')
    )

    user=models.OneToOneField(User, on_delete=models.CASCADE)
    role=models.CharField(max_length=10, choices=ROLL_CHOICES)

    def __str__(self):
        return f"{self.user.username ({self.role})}"
    
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']