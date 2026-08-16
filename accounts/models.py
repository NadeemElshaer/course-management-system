from django.db import models
from django.contrib.auth.models import User


class Student(models.Model):
    """Linked one-to-one with Django's built-in User model."""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student')
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.get_username()
