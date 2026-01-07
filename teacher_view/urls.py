from django.urls import path
from .views import teacher_fill_profile, teacher_dashboard

urlpatterns = [
    path('fill-profile/', teacher_fill_profile, name='teacher_fill_profile'),
    path('dashboard/', teacher_dashboard, name='teacher_dashboard'),
]
