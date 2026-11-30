from datetime import timedelta
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile")
    photo = models.ImageField(upload_to="profiles/", blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s profile"


class Workshop(models.Model):
    title = models.CharField(max_length=200)
    speaker_name = models.CharField(max_length=150)
    speaker_email = models.EmailField()
    session_date = models.DateTimeField()
    duration_minutes = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    venue = models.CharField(max_length=200)
    seat_limit = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    description = models.TextField()
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="workshops")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["session_date"]

    def clean(self):
        errors = {}
        if self.session_date and self.session_date <= timezone.now():
            errors["session_date"] = "Workshop date must be in the future."
        if self.duration_minutes is not None and not (1 <= self.duration_minutes <= 720):
            errors["duration_minutes"] = "Duration must be between 1 and 720 minutes."
        if self.seat_limit is not None and self.seat_limit < 1:
            errors["seat_limit"] = "Seat capacity must be positive."
        if errors:
            raise ValidationError(errors)

    @property
    def is_upcoming(self):
        return self.session_date > timezone.now()

    def __str__(self):
        return self.title


class WorkshopProposal(models.Model):
    STATUS_CHOICES = [("Pending", "Pending"), ("Reviewed", "Reviewed"), ("Accepted", "Accepted")]
    submitted_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    proposed_speaker = models.CharField(max_length=150)
    proposed_date = models.DateTimeField()
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Pending")
    submitted_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.proposed_date and self.proposed_date <= timezone.now():
            raise ValidationError({"proposed_date": "Proposed date must be in the future."})

    def __str__(self):
        return self.title
