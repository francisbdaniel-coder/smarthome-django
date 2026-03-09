from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth import update_session_auth_hash
from .forms import EditProfileForm


def profile_view(request):
     user = User.objects.first()   # temporary since no login
     return render(request, "profile.html", {"user": user})


def edit_profile(request):
    user = User.objects.first()  # temporary user for testing

    if request.method == "POST":
        form = EditProfileForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("profile")
    else:
        form = EditProfileForm(instance=user)

    return render(request, "editprofile.html", {"form": form})


def change_password(request):
    user = User.objects.first()

    if request.method == "POST":
        form = PasswordChangeForm(user, request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Password changed successfully!")
            return redirect("profile")
    else:
        form = PasswordChangeForm(user)

    return render(request, "changepassword.html", {"form": form})