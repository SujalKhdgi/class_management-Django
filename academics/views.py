from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from teacher_view.models import Teacher
from student_view.models import Student
from .models import Subject, Marks, Attendance
from login.models import Profile

@login_required
def create_subject(request):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'TEACHER':
        return redirect('login')

    teacher = profile.teacher

    if request.method == 'POST':
        subject_name = request.POST['name']
        Subject.objects.create(name=subject_name, teacher=teacher)
        return redirect('teacher_dashboard')

    return render(request, 'academics/create_subject.html')


@login_required
def add_marks(request, subject_id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'TEACHER':
        return redirect('login')

    subject = Subject.objects.get(id=subject_id)

    if request.method == 'POST':
        student_id = request.POST['student']
        marks_obtained = request.POST['marks']

        student = Student.objects.get(id=student_id)
        Marks.objects.create(student=student, subject=subject, marks_obtained=marks_obtained)

        return redirect('teacher_dashboard')

    students = Student.objects.all()
    return render(request, 'academics/add_marks.html', {'subject': subject, 'students': students})


@login_required
def add_attendance(request, subject_id):
    profile = Profile.objects.get(user=request.user)
    if profile.role != 'TEACHER':
        return redirect('login')

    subject = Subject.objects.get(id=subject_id)

    if request.method == 'POST':
        student_id = request.POST['student']
        present = request.POST.get('present') == 'on'

        student = Student.objects.get(id=student_id)
        Attendance.objects.create(student=student, subject=subject, present=present)

        return redirect('teacher_dashboard')

    students = Student.objects.all()
    return render(request, 'academics/add_attendance.html', {'subject': subject, 'students': students})
