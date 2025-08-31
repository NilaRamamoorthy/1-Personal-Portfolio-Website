from django import forms
from .models import Project, ContactMessage

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = "__all__"

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ["name", "email", "message"]

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email.endswith("@"):
            # basic email validation, can improve
            return email
        return email
