# myapp/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.conf import settings
from django.contrib import messages
from .models import CustomUser


# Register
def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        role = request.POST.get("role")

        if CustomUser.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return redirect("register")

        user = CustomUser.objects.create_user(username=username, password=password, role=role)
        messages.success(request, "User registered successfully")
        return redirect("login")

    return render(request, "register.html")


# Login
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # Role-based redirection
            if user.role == "admin":
                return redirect("admin_dashboard")
            elif user.role == "teacher":
                return redirect("teacher_dashboard")
            elif user.role == "student":
                return redirect("student_dashboard")
        else:
            messages.error(request, "Invalid credentials")
            return redirect("login")

    return render(request, "login.html")


# Logout
def logout_view(request):
    logout(request)
    return redirect("login")


# Dashboards (role-based)
@login_required
def admin_dashboard(request):
    return render(request, "admin.html")

@login_required
def teacher_dashboard(request):
    return render(request, "teacher.html")

@login_required
def student_dashboard(request):
    return render(request, "student.html")
