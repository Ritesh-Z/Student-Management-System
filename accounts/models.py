"""
Models for the accounts app.

Defines the Profile model (extending Django's User with role and avatar)
and the Teacher model for managing teacher-specific data.
Includes signals to auto-create a Profile whenever a new User is created.
"""

from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class Profile(models.Model):
    """
    Extended user profile storing role information and profile image.
    
    Each Django User gets a one-to-one Profile that determines their
    access level (Admin, Teacher, or Student) across the system.
    """
    ROLE_CHOICES = (
        ('Admin', 'Admin'),
        ('Teacher', 'Teacher'),
        ('Student', 'Student'),
    )
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='Student')
    profile_image = models.ImageField(upload_to='profile_pics/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.role}"


class Teacher(models.Model):
    """
    Teacher model storing professional details.
    
    Optionally linked to a Django User account for login capabilities.
    Contains teacher-specific fields like qualification and teacher ID.
    """
    user = models.OneToOneField(
        User, on_delete=models.CASCADE,
        related_name='teacher_profile',
        null=True, blank=True
    )
    teacher_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True)
    qualification = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


# ----- Signals: Auto-create / save Profile on User creation -----

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """Automatically create a Profile instance when a new User is created."""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, created, **kwargs):
    """Automatically save the Profile whenever the User is saved."""
    if hasattr(instance, 'profile'):
        instance.profile.save()
