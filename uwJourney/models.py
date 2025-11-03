
from django.db import models

class AboutMe(models.Model):
    title = models.CharField(max_length=100, default="About Me")
    content = models.TextField()
    profile_picture = models.ImageField(
        upload_to='profile_pics/',
        blank=True,
        null=True,
        help_text="Upload your profile picture"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class LearningJourney(models.Model):
    title = models.CharField(max_length=150, default="My Learning Journey")
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class AdminScreenshot(models.Model):
    title = models.CharField(max_length=200, help_text="Title for the screenshot")
    image = models.ImageField(
        upload_to='admin_screenshots/',
        help_text="Upload admin interface screenshot"
    )
    description = models.TextField(help_text="Brief description of what this screenshot shows")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title