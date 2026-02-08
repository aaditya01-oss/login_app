from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
class User(AbstractUser):
  """
  Custom User model extending Django's AbstractUser.
  """
  USER_TYPE_CHOICES = (
    ('User', 'User'),
  )
  user_type = models.CharField(
    max_length=20,
    choices=USER_TYPE_CHOICES,
    default='user'
  )
  def __str__(self):
    return f"{self.username} ({self.get_user_type_display()})"
  def is_user(self):
    """Helper method to check if user is a librarian"""
    return self.user_type == 'user'