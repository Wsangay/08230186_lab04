from django.shortcuts import render
from .models import LearningJourney, AdminScreenshot, PersonalInfo

def index(request):
    """
    View for the index page - displays learning journey and admin screenshots
    """
    # Get all learning journey entries
    learning_entries = LearningJourney.objects.all().order_by('-created_at')
    
    # Get all admin screenshots
    admin_screenshots = AdminScreenshot.objects.all().order_by('-uploaded_at')
    
    context = {
        'learning_entries': learning_entries,
        'admin_screenshots': admin_screenshots,
    }
    return render(request, 'index.html', context)

def about_me(request):
    """
    View for the about me page - displays personal information
    """
    # Get personal info (assuming one entry)
    personal_info = PersonalInfo.objects.first()
    
    context = {
        'personal_info': personal_info,
    }
    return render(request, 'aboutMe.html', context)