from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Blog, Category
from django.db.models import Q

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

def search(request):
    keyword = request.GET.get('keyword')
    blogs = Blog.objects.filter(Q(title__icontains=keyword) | Q(description__icontains=keyword) | Q(blog_body__icontains=keyword) , status='Published')
    context = {
        'blogs':blogs,
        'keyword':keyword,
    }
    return render(request, 'search.html', context)