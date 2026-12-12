from django import forms
from .models import ProjectEnquiry


class ProjectEnquiryForm(forms.ModelForm):

    PROJECT_STATUS = [
        ("New Project", "New Project"),
        ("Existing Project", "Existing Project"),
    ]

    DEVELOPMENT_SCOPE = [
        ("Frontend Only", "Frontend Only"),
        ("Backend Only", "Backend Only"),
        ("Frontend + Backend", "Frontend + Backend"),
        ("Complete Development", "Complete Development"),
        ("Not Sure", "Not Sure"),
    ]

    project_status = forms.ChoiceField(
        choices=PROJECT_STATUS
    )

    development_scope = forms.ChoiceField(
        choices=DEVELOPMENT_SCOPE
    )

    class Meta:
        model = ProjectEnquiry
        fields = "__all__"
        exclude = ["created_at"]

        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "deadline": forms.DateInput(attrs={"type": "date"}),
            "business_description": forms.Textarea(attrs={"rows": 3}),
            "problem_statement": forms.Textarea(attrs={"rows": 3}),
            "required_features": forms.Textarea(attrs={"rows": 4}),
            "additional_info": forms.Textarea(attrs={"rows": 3}),
            "attachment": forms.ClearableFileInput(),
        }

    def clean(self):
        cleaned_data = super().clean()
        start = cleaned_data.get("start_date")
        deadline = cleaned_data.get("deadline")

        if start and deadline and deadline < start:
            self.add_error(
                "deadline",
                "Completion date cannot be before the start date."
            )

        return cleaned_data