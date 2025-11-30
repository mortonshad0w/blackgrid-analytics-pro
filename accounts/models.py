from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    org_id = models.IntegerField(null=True, blank=True)

    def __str__(self):
        return self.username