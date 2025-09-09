from django.shortcuts import render

# Create your views here.

def blogpage(request):
    return render(request,"index.html")

def read(request):
    return render(request,"readmore.html")
