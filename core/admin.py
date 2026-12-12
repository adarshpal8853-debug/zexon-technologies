
from django.contrib import admin
from .models import ContactEnquiry, ProjectEnquiry


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "email",
        "phone",
        "service",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "email",
        "phone",
        "service",
    )

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)


@admin.register(ProjectEnquiry)
class ProjectEnquiryAdmin(admin.ModelAdmin):

    list_display = (
        "project_name",
        "name",
        "company",
        "project_type",
        "budget",
        "workflow_status",
        "progress",
        "created_at",
    )

    list_filter = (
        "workflow_status",
        "project_type",
        "priority",
        "budget",
        "created_at",
    )

    search_fields = (
        "project_name",
        "name",
        "email",
        "company",
        "phone",
    )

    list_editable = (
        "workflow_status",
        "progress",
    )

    readonly_fields = ("created_at",)

    ordering = ("-created_at",)

    fieldsets = (
        ("Client Information", {
            "fields": (
                "name",
                "company",
                "email",
                "phone",
                "location",
                "client",
            )
        }),

        ("Project Information", {
            "fields": (
                "project_name",
                "project_type",
                "project_status",
                "business_description",
                "problem_statement",
                "required_features",
                "target_users",
                "reference_url",
                "development_scope",
            )
        }),

        ("Budget and Timeline", {
            "fields": (
                "budget",
                "start_date",
                "deadline",
                "priority",
            )
        }),

        ("Project Management", {
            "fields": (
                "workflow_status",
                "progress",
            )
        }),

        ("Additional Information", {
            "fields": (
                "attachment",
                "additional_info",
                "contact_method",
                "created_at",
            )
        }),
    )
