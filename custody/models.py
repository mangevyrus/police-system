from django.db import models
from django.conf import settings
from evidence.models import Evidence


class CustodyLog(models.Model):

    ACTIONS = [
        ('COLLECTED', 'Collected'),
        ('TRANSFERRED', 'Transferred'),
        ('RECEIVED', 'Received'),
        ('RELEASED', 'Released'),
        ('RETURNED', 'Returned'),
        ('SUBMITTED_TO_COURT', 'Submitted To Court'),
    ]

    evidence = models.ForeignKey(
        Evidence,
        on_delete=models.CASCADE,
        related_name='custody_logs'
    )

    performed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='performed_actions'
    )

    received_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='received_actions'
    )

    action = models.CharField(
        max_length=50,
        choices=ACTIONS
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    action_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.evidence.evidence_number} - {self.action}"