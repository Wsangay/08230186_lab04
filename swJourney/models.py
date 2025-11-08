from django.db import models

class LearningJourney(models.Model):
    """
    Simplified model to store learning journey information
    """
    title = models.CharField(max_length=200, help_text="Enter the title of what you learned")
    description = models.TextField(help_text="Describe your learning experience")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class AdminScreenshot(models.Model):
    """
    Model to store admin interface screenshots separately
    """
    title = models.CharField(max_length=200, help_text="Title for the screenshot (e.g., Admin Dashboard, Learning Journey Admin)")
    screenshot = models.ImageField(upload_to='admin_screenshots/', help_text="Upload screenshot of admin interface")
    description = models.TextField(blank=True, help_text="Optional description of what this screenshot shows")
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class PersonalInfo(models.Model):
    """
    Model to store personal information
    """
    full_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    about_me = models.TextField()
    email = models.EmailField()
    interests = models.TextField()
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True, help_text="Upload your profile picture")
    
    def __str__(self):
        return self.full_name