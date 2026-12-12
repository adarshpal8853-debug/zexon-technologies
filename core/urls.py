
from django.urls import path
from . import views
from . import client_views


urlpatterns = [

    # Main Website Pages
    path("", views.home, name="home"),

    path("about/", views.about, name="about"),

    path("services/", views.services, name="services"),

    path("solutions/", views.solutions, name="solutions"),

    path("contact/", views.contact, name="contact"),

    # Project Enquiry
    path(
        "project-enquiry/",
        views.project_enquiry,
        name="project_enquiry"
    ),

    # Client Authentication
    path(
        "client/register/",
        client_views.client_register,
        name="client_register"
    ),

    path(
        "client/login/",
        client_views.client_login,
        name="client_login"
    ),

    path(
        "client/logout/",
        client_views.client_logout,
        name="client_logout"
    ),

    # Client Dashboard
    path(
        "client/dashboard/",
        client_views.client_dashboard,
        name="client_dashboard"
    ),

]
