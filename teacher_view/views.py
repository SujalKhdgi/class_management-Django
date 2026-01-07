from django.shortcuts import render, redirect
from login.models import Profile
from .models import Teacher
from django.contrib.auth.decorators import login_required

def generate_employee_id():
    last_teacher = Teacher.objects.order_by('-id').first()
    if last_teacher:
        last_id = int(last_teacher.employee_id)
        return f"{last_id + 1:03d}"  # 001, 002, ...
    return "001"





@login_required
def teacher_fill_profile(request):
    profile = Profile.objects.get(user=request.user)

    if profile.role != 'TEACHER':
        return redirect('login')  # only teachers allowed

    # Check if teacher profile already exists
    if hasattr(profile, 'teacher'):
        return redirect('teacher_dashboard')

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        employee_id = generate_employee_id()

        employee_id = generate_employee_id()
        Teacher.objects.create(
            profile=profile,
            employee_id=employee_id,
            name=name,
            email=email,
            department=department
        )

        return redirect('teacher_dashboard')

    return render(request, 'teacher_view/fill_profile.html')


@login_required
def teacher_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    teacher = getattr(profile, 'teacher', None)

    # Get subjects created by this teacher
    subjects = teacher.subjects.all() if teacher else []

    return render(request, 'teacher_view/dashboard.html', {
        'teacher': teacher,
        'subjects': subjects
    })

