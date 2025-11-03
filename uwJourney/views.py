
from django.shortcuts import render
from .models import AboutMe, LearningJourney, AdminScreenshot

def index(request):
    """Home page view - Display ALL Learning Journeys and Screenshots"""
    journeys = LearningJourney.objects.all().order_by('-created_at')
    screenshots = AdminScreenshot.objects.all().order_by('-created_at')
    
    return render(request, 'index.html', {
        'journeys': journeys,
        'screenshots': screenshots
    })

def about(request):
    """About me page view"""
    try:
        about_me = AboutMe.objects.latest('created_at')
    except AboutMe.DoesNotExist:
        about_me = AboutMe(
            title="About Me",
            content="Write about yourself here..."
        )
    
    return render(request, 'aboutMe.html', {'about_me': about_me})