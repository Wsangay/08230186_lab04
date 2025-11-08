from django.contrib import admin
from .models import LearningJourney, AdminScreenshot, PersonalInfo

@admin.register(LearningJourney)
class LearningJourneyAdmin(admin.ModelAdmin):
    """
    Admin interface for LearningJourney model - Simplified
    """
    list_display = ['title', 'created_at']
    search_fields = ['title', 'description']
    fields = ['title', 'description']  # Only show title and description fields

@admin.register(AdminScreenshot)
class AdminScreenshotAdmin(admin.ModelAdmin):
    """
    Admin interface for AdminScreenshot model
    """
    list_display = ['title', 'uploaded_at', 'has_screenshot']
    list_filter = ['uploaded_at']
    search_fields = ['title', 'description']
    fields = ['title', 'screenshot', 'description']
    
    def has_screenshot(self, obj):
        return bool(obj.screenshot)
    has_screenshot.boolean = True
    has_screenshot.short_description = 'Screenshot Uploaded'

@admin.register(PersonalInfo)
class PersonalInfoAdmin(admin.ModelAdmin):
    """
    Admin interface for PersonalInfo model
    """
    list_display = ['full_name', 'student_id', 'email', 'has_profile_picture']
    
    def has_profile_picture(self, obj):
        return bool(obj.profile_picture)
    has_profile_picture.boolean = True
    has_profile_picture.short_description = 'Has Profile Picture'