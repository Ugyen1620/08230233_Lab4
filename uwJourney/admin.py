# uwJourney/admin.py
from django.contrib import admin
from django.utils.html import mark_safe
from .models import AboutMe, LearningJourney, AdminScreenshot

@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'content')
    readonly_fields = ('profile_picture_preview',)
    
    def profile_picture_preview(self, obj):
        if obj.profile_picture:
            return mark_safe(f'<img src="{obj.profile_picture.url}" style="width: 100px; height: 100px; object-fit: cover;" />')
        return "No image"
    
    profile_picture_preview.short_description = 'Profile Picture Preview'

@admin.register(LearningJourney)
class LearningJourneyAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('title', 'content')

@admin.register(AdminScreenshot)
class AdminScreenshotAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at', 'image_preview')
    list_filter = ('created_at',)
    search_fields = ('title', 'description')
    readonly_fields = ('image_preview',)
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="width: 200px; height: auto; border: 1px solid #ddd; border-radius: 5px;" />')
        return "No image"
    
    image_preview.short_description = 'Preview'