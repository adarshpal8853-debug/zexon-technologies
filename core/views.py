from django.shortcuts import render, redirect
from .models import ContactEnquiry


def home(request):
    return render(request, "core/home.html")


def about(request):
    return render(request, "core/about.html")


def services(request):
    return render(request, "core/services.html")


def contact(request):

    if request.method == "POST":

        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        service = request.POST.get("service")
        message = request.POST.get("message")

        ContactEnquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            service=service,
            message=message,
        )

        return redirect("contact")

    return render(request, "core/contact.html")

def solutions(request):
    return render(request, "core/solutions.html")

from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ProjectEnquiryForm


def project_enquiry(request):

    if request.method == "POST":
        form = ProjectEnquiryForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Your project enquiry has been submitted successfully. "
                "We will contact you soon."
            )

            return redirect("project_enquiry")

        messages.error(
            request,
            "Please correct the errors and submit again."
        )

    else:
        form = ProjectEnquiryForm()

    return render(
        request,
        "core/project_enquiry.html",
        {"form": form}
    )
def home(request):
    form = ProjectEnquiryForm()
    return render(request, "core/home.html", {"form": form})


from django.http import HttpResponse
from django.contrib.staticfiles import finders


def service_worker(request):
    file_path = finders.find("core/service-worker.js")

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read()

    response = HttpResponse(
        content,
        content_type="application/javascript"
    )

    response["Service-Worker-Allowed"] = "/"

    return response
