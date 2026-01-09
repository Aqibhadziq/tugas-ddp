from django.shortcuts import render

def home(request):
    return render(request, 'webnf/home.html')

def about(request):
    return render(request, 'webnf/about.html')

def gallery(request):
    return render(request, 'webnf/gallery.html')