from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db import models

class CustomUser(AbstractUser):
    student_id=models.CharField(max_length=20, blank=True)
    faculty=models.CharField(max_length=120, blank=True)
    def __str__(self):
        return self.username


class InternshipRequest(models.Model):
    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("Approved", "Approved"),
        ("Rejected", "Rejected"),
    ]

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="internship_requests"
    )
    company_name = models.CharField(max_length=150)
    position = models.CharField(max_length=150)

    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    reviewed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="reviewed_internship_requests"
    )

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.company_name} - {self.student.username}"
