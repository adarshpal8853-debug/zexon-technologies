
from django.db import models
from django.conf import settings


# ==========================================
# CONTACT ENQUIRY MODEL
# ==========================================

class ContactEnquiry(models.Model):

    STATUS_CHOICES = [
        ("new", "New"),
        ("contacted", "Contacted"),
        ("discussion", "In Discussion"),
        ("proposal", "Proposal Sent"),
        ("converted", "Converted"),
        ("closed", "Closed"),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    service = models.CharField(max_length=150, blank=True)
    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="new"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# ==========================================
# PROJECT ENQUIRY MODEL
# ==========================================

class ProjectEnquiry(models.Model):

    PROJECT_TYPES = [
        ("Website", "Website"),
        ("Web Application", "Web Application"),
        ("E-commerce", "E-commerce"),
        ("Mobile App", "Mobile App"),
        ("Software", "Software"),
        ("Other", "Other"),
    ]

    BUDGET_CHOICES = [
        ("Below ₹10,000", "Below ₹10,000"),
        ("₹10,000 - ₹25,000", "₹10,000 - ₹25,000"),
        ("₹25,000 - ₹50,000", "₹25,000 - ₹50,000"),
        ("₹50,000 - ₹1,00,000", "₹50,000 - ₹1,00,000"),
        ("Above ₹1,00,000", "Above ₹1,00,000"),
        ("Not decided", "Not decided"),
    ]

    PRIORITY_CHOICES = [
        ("Normal", "Normal"),
        ("Urgent", "Urgent"),
        ("Flexible", "Flexible"),
    ]

    CONTACT_CHOICES = [
        ("Email", "Email"),
        ("WhatsApp", "WhatsApp"),
        ("Phone", "Phone"),
    ]

    # Client Information
    name = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    location = models.CharField(max_length=150, blank=True)

    # Project Information
    project_name = models.CharField(max_length=200)

    project_type = models.CharField(
        max_length=50,
        choices=PROJECT_TYPES
    )

    project_status = models.CharField(max_length=50)

    business_description = models.TextField()
    problem_statement = models.TextField()
    required_features = models.TextField()
    target_users = models.CharField(max_length=250)

    reference_url = models.URLField(blank=True)
    development_scope = models.CharField(max_length=200)

    # Budget and Timeline
    budget = models.CharField(
        max_length=50,
        choices=BUDGET_CHOICES
    )

    start_date = models.DateField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)

    priority = models.CharField(
        max_length=20,
        choices=PRIORITY_CHOICES
    )

    # Project Attachment
    attachment = models.FileField(
        upload_to="project_enquiries/",
        blank=True,
        null=True
    )

    additional_info = models.TextField(blank=True)

    contact_method = models.CharField(
        max_length=20,
        choices=CONTACT_CHOICES
    )

    # Client Account Linking
    client = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="client_projects"
    )

    # Project Workflow
    WORKFLOW_STATUS = [
        ("new", "New Enquiry"),
        ("review", "Under Review"),
        ("proposal", "Proposal Sent"),
        ("approved", "Approved"),
        ("development", "In Development"),
        ("testing", "Testing"),
        ("completed", "Completed"),
        ("rejected", "Rejected"),
    ]

    workflow_status = models.CharField(
        max_length=20,
        choices=WORKFLOW_STATUS,
        default="new"
    )

    # Project Progress Percentage
    progress = models.PositiveSmallIntegerField(default=0)

    # Submission Date
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project_name} - {self.name}"

    class Meta:
        ordering = ["-created_at"]
