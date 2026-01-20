from django.shortcuts import render

# Create your views here.
def Index(request):
    return render(render,"index.html")

    # Create your views here.
def Events(request):
    return render(request, "events.html")