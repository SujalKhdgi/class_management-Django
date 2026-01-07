from django.shortcuts import render, redirect
from login.models import Profile
from .models import Student
from django.contrib.auth.decorators import login_required

def generate_roll_no():
    last_student = Student.objects.order_by('-id').first()
    if last_student:
        last_roll = int(last_student.roll_no)
        return f"{last_roll + 1:03d}"  # 001, 002, 003
    return "001"


@login_required
def student_fill_profile(request):
    profile = Profile.objects.get(user=request.user)

    if profile.role != 'STUDENT':
        return redirect('login')  # only students allowed

    # Check if student profile already exists
    if hasattr(profile, 'student'):
        return redirect('student_dashboard')

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        roll_no = generate_roll_no()
        Student.objects.create(
            profile=profile,
            roll_no=roll_no,
            name=name,
            email=email,
            department=department
        )


        return redirect('student_dashboard')

    return render(request, 'student_view/fill_profile.html')


@login_required
def student_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    student = getattr(profile, 'student', None)
    return render(request, 'student_view/dashboard.html', {'student': student})
