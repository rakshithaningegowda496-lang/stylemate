from django.shortcuts import render

from .models import Profile

def profile(request):
    if request.method == "POST":
        data = request.POST
        Profile.objects.create(
            skin_tone=data.get('skin_tone'),
            skin_type=data.get('skin_type'),
            body_type=data.get('body_type'),
            gender=data.get('gender'),
            location=data.get('location')
        )

    return render(request, "profile.html")# Create your views here.
