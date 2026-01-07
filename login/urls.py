from django.urls import path
from .views import login_view, logout_view, first_login_update

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('first-login/', first_login_update, name='first_login_update'),
]
