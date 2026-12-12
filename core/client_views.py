from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm

from .client_forms import ClientRegistrationForm
from .models import ProjectEnquiry


def client_register(request):

    if request.method == "POST":
        form = ClientRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your account has been created successfully. Please login."
            )

            return redirect("client_login")

    else:
        form = ClientRegistrationForm()

    return render(
        request,
        "core/client_register.html",
        {"form": form}
    )


def client_login(request):

    if request.method == "POST":
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            return redirect("client_dashboard")

    else:
        form = AuthenticationForm()

    return render(
        request,
        "core/client_login.html",
        {"form": form}
    )


@login_required(login_url="client_login")
def client_logout(request):

    logout(request)

    return redirect("client_login")


@login_required(login_url="client_login")
def client_dashboard(request):

    projects = ProjectEnquiry.objects.filter(
        client=request.user
    )

    return render(
        request,
        "core/client_dashboard.html",
        {"projects": projects}
    )