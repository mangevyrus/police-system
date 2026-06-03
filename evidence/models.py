from django.db import models
from django.conf import settings
from cases.models import Case


class Evidence(models.Model):

    EVIDENCE_TYPES = [
        ('DOCUMENT', 'Document'),
        ('IMAGE', 'Image'),
        ('VIDEO', 'Video'),
        ('WEAPON', 'Weapon'),
        ('DIGITAL', 'Digital Evidence'),
        ('PHYSICAL', 'Physical Evidence'),
    ]

    evidence_number = models.CharField(
        max_length=50,
        unique=True
    )

    case = models.ForeignKey(
        Case,
        on_delete=models.CASCADE,
        related_name='evidence_items'
    )

    evidence_type = models.CharField(
        max_length=30,
        choices=EVIDENCE_TYPES
    )

    description = models.TextField()

    storage_location = models.CharField(
        max_length=255
    )

    collected_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )

    date_collected = models.DateTimeField(
        auto_now_add=True
    )

    status = models.CharField(
        max_length=50,
        default='IN_STORAGE'
    )
    file = models.FileField(
    upload_to='evidence/',
    null=True,
    blank=True
)
    

    def __str__(self):
        return self.evidence_number