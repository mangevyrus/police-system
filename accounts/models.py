from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):

    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('INVESTIGATOR', 'Investigator'),
        ('STORE_OFFICER', 'Store Officer'),
        ('RECORD_OFFICER', 'Record Officer'),
        ('SUPERVISOR', 'Supervisor'),
    )

    role = models.CharField(
        max_length=30,
        choices=ROLE_CHOICES
    )