from django.shortcuts import render

# Create your views here.
def index(request):
    return render(render, "index.html")

def base(request):
    return render(render, "base.html")