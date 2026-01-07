from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.contrib.auth.models import User
from .models import Profile
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .models import Profile
from student_view.models import Student
from teacher_view.models import Teacher


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(username=username, password=password)
        if user:
            profile = Profile.objects.get(user=user)

            # First login check
            if profile.is_first_login:
                auth_login(request, user)
                return redirect('first_login_update')
            
            auth_login(request, user)
            if profile.role == 'STUDENT':
                return redirect('student_dashboard')
            elif profile.role == 'TEACHER':
                return redirect('teacher_dashboard')
        else:
            return render(request, 'login/login.html', {'error': 'Invalid credentials'})

    return render(request, 'login/login.html')


def logout_view(request):
    auth_logout(request)
    return redirect('login')


@login_required
def first_login_update(request):
    profile = request.user.profile
    if not profile.is_first_login:
        # already updated, redirect to dashboard
        if profile.role == 'STUDENT':
            return redirect('student_dashboard')
        else:
            return redirect('teacher_dashboard')

    if request.method == 'POST':
        # get data from form
        new_password = request.POST['password']
        # update password
        user = request.user
        user.set_password(new_password)
        user.save()

        # update profile info
        if profile.role == 'STUDENT':
            roll_no = Student.objects.count() + 1
            Student.objects.create(
                user=user,
                roll_no=roll_no,
                name=request.POST['name'],
                email=request.POST['email'],
                phone=request.POST['phone'],
            )
        else:  # TEACHER
            Teacher.objects.create(
                user=user,
                name=request.POST['name'],
                email=request.POST['email'],
                phone=request.POST['phone'],
            )

        # mark first login complete
        profile.is_first_login = False
        profile.save()

        messages.success(request, "Profile updated successfully")
        if profile.role == 'STUDENT':
            return redirect('student_dashboard')
        else:
            return redirect('teacher_dashboard')

    return render(request, 'login/first_login_update.html', {'profile': profile})
