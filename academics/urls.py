from django.urls import path
from .views import create_subject, add_marks, add_attendance

urlpatterns = [
    path('create-subject/', create_subject, name='create_subject'),
    path('add-marks/<int:subject_id>/', add_marks, name='add_marks'),
    path('add-attendance/<int:subject_id>/', add_attendance, name='add_attendance'),
]
