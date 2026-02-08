from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User
@admin.register(User)
class CustomUserAdmin(UserAdmin):
  """
  Custom admin interface for User model.
  Extends Django's built-in UserAdmin.
  """
  # Fields to display in the user list
  list_display = ['username', 'email','is_active']
  # Filters in the sidebar
  list_filter = ['is_active']
  # Search functionality
  search_fields = ['username', 'email', 'first_name', 'last_name']

