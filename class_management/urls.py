from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('login.urls')),

    # Student app
    path('student/', include('student_view.urls')),

    # Teacher app
    path('teacher/', include('teacher_view.urls')),

    # Academics app
    path('academics/', include('academics.urls')),
]
