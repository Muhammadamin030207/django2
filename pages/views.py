from django.shortcuts import render
from .models import Blog
from django.core.paginator import Paginator

def index(request):
    query = request.GET.get('q', '').strip()

    if query:
        blogs = Blog.objects.filter(
            title__icontains=query
        ) | Blog.objects.filter(
            content__icontains=query
        )
    else:
        blogs = Blog.objects.all().order_by('-created_at')

    data = {
        'blogs': blogs,
        'query': query
    }
    return render(request, 'pages/index.html', context=data)


def datail(request, slug):
    blog = Blog.objects.get(slug=slug)
    return render(request, 'pages/datail.html', {'blog': blog})


def Login(request):
    return render(request, 'pages/Login.html')


def about(request):
    return render(request, 'pages/about.html')


def contact(request):
    return render(request, 'pages/contact.html')
