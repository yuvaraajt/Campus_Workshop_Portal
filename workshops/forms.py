from pathlib import Path
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .models import Profile, Workshop, WorkshopProposal

ALLOWED_IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_IMAGE_SIZE = 2 * 1024 * 1024


def validate_profile_image(image):
    if image:
        ext = Path(image.name).suffix.lower()
        if ext not in ALLOWED_IMAGE_EXTENSIONS:
            raise ValidationError("Only JPG, JPEG, PNG and WEBP images are allowed.")
        if image.size > MAX_IMAGE_SIZE:
            raise ValidationError("Image must be 2 MB or smaller.")


class SignupForm(UserCreationForm):
    email = forms.EmailField(required=True)
    photo = forms.ImageField(required=False, validators=[validate_profile_image])

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2", "photo"]

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            Profile.objects.create(user=user, photo=self.cleaned_data.get("photo"))
        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["photo"]

    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        validate_profile_image(photo)
        return photo



class WorkshopForm(forms.ModelForm):
    session_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )

    class Meta:
        model = Workshop
        fields = [
            "title", "speaker_name", "speaker_email",
            "session_date", "duration_minutes",
            "venue", "seat_limit", "description"
        ]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4})
        }

    def clean_speaker_name(self):
        name = self.cleaned_data["speaker_name"].strip()

        import re
        if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", name):
            raise forms.ValidationError(
                "Speaker name must contain only letters, spaces, hyphens, apostrophes or periods."
            )
        return name

    def clean_speaker_email(self):
        email = self.cleaned_data["speaker_email"].strip().lower()

        if not email.endswith("@gmail.com"):
            raise forms.ValidationError(
                "Please enter a valid Gmail address (example@gmail.com)."
            )
        return email

    def clean_venue(self):
        venue = self.cleaned_data["venue"].strip()

        if not any(char.isalpha() for char in venue):
            raise forms.ValidationError(
                "Enter a valid venue name or address, not just numbers."
            )
        return venue

    def clean_seat_limit(self):
        value = self.cleaned_data["seat_limit"]
        if value <= 0:
            raise forms.ValidationError(
                "Seat capacity must be positive."
            )
        return value

    def clean_duration_minutes(self):
        value = self.cleaned_data["duration_minutes"]
        if not 1 <= value <= 720:
            raise forms.ValidationError(
                "Duration must be between 1 and 720 minutes."
            )
        return value


class ProposalForm(forms.ModelForm):
    proposed_date = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"}
        )
    )

    class Meta:
        model = WorkshopProposal
        fields = [
            "title",
            "proposed_speaker",
            "proposed_date",
            "description"
        ]
