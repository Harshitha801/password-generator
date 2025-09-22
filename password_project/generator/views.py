from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
import random

# Character set for password
characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!#$%&'()*+,-./:;<=>?@[\\]^_`{|}~"

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password")
            return redirect("login")

    return render(request, "login.html")


def dashboard_view(request):
    if not request.user.is_authenticated:
        return redirect("login")

    password = None
    if request.method == "POST":
        length = int(request.POST.get("length", 8))
        repeat = request.POST.get("repeat", "2")

        if repeat == "1":  # no repetition
            if length > len(characters):
                messages.error(request, "Length too long without repetition!")
            else:
                chars = list(characters)
                password = "".join(random.sample(chars, length))
        else:  # allow repetition
            password = "".join(random.choices(characters, k=length))

    return render(request, "dashboard.html", {"password": password})


def logout_view(request):
    logout(request)
    return redirect("login")
