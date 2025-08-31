from django.shortcuts import render

# Create your views here.
# views.py
from django.shortcuts import render, redirect
from .models import Profile

def upload_image(request):
    if request.method == "POST":
        name = request.POST.get("name")
        image = request.FILES.get("image")
        Profile.objects.create(name=name, image=image)
        return redirect("upload_image")

    profiles = Profile.objects.all()
    return render(request, "upload.html", {"profiles": profiles})
