from django.db import models
from django.conf import settings


class Case(models.Model):

    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('UNDER_INVESTIGATION', 'Under Investigation'),
        ('PENDING', 'Pending'),
        ('CLOSED', 'Closed'),
    ]

    case_number = models.CharField(
        max_length=50,
        unique=True
    )

    title = models.CharField(
        max_length=255
    )

    crime_type = models.CharField(
        max_length=100
    )

    description = models.TextField()

    location = models.CharField(
        max_length=255
    )

    date_opened = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='OPEN'
    )

    investigator = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assigned_cases'
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='created_cases'
    )

    def __str__(self):
        return self.case_number