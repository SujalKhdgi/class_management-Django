from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import profile
from .forms import RegisterForm
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib import messages



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            profile.objects.create(
                user=user,
                role=request.POST.get('role')
            )
            return redirect('login')
    else:
        form = RegisterForm()

    return render(request, 'login/register.html', {'form': form})

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')  # Replace 'home' with your dashboard view name
        else:
            messages.error(request, "Invalid username or password")
    return render(request, 'login/login.html')
