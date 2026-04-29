from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest

from .models import Category, News
from .forms import NewForm


def home(request):
    categories = Category.objects.all()
    news = News.objects.all()
    
    context = {
        'categories': categories,
        'news': news,
        'title': "Mashinalar savdosi"
    }
    
    return render(request, 'main/index.html', context)


def new_detail(request, new_id):
    new = News.objects.get(id=new_id)
    categories = Category.objects.all()
    context = {
        'new': new,
        'categories': categories
    }
    return render(request, 'main/detail.html', context)


def new_by_category(request, category_id):

    categories = Category.objects.all()
    news = News.objects.filter(category_id=category_id)
    
    context = {
        'categories': categories,
        'news': news
    }
    return render(request, 'main/index.html', context)


def add_new(request: HttpRequest):
    if request.method == 'POST':
        form = NewForm(data=request.POST, files=request.FILES)
        if form.is_valid():
            new = form.save()
            return redirect('detail', new.id)
    form = NewForm()
    context = {
        'form': form
    }
    return render(request, 'main/add_news.html', context)
    