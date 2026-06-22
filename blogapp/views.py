from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Blog, Category

def category_posts(request, id):
    posts = Blog.objects.filter(status='Published', category = id)
    category = get_object_or_404(Category, pk=id)
    context = {
        'posts':posts,
        'category':category,
    }
    return render(request, 'category_posts.html', context)

def blogs(request, slug):
    blog = get_object_or_404(Blog, slug=slug, status='Published')
    context = {
        'blog':blog,
    }
    return render(request, 'blog.html',context)