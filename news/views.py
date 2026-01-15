from django.shortcuts import render, get_object_or_404
from .models import Category, News


def index(request):
    """
    Головна сторінка - список категорій.
    """
    categories = Category.objects.all()
    featured_news = News.objects.filter(is_featured=True)[:3]
    recent_news = News.objects.all()[:6]
    
    context = {
        'categories': categories,
        'featured_news': featured_news,
        'recent_news': recent_news,
    }
    return render(request, 'news/index.html', context)


def category_detail(request, slug):
    """
    Сторінка категорії з новинами.
    """
    category = get_object_or_404(Category, slug=slug)
    news_list = News.objects.filter(category=category)
    
    context = {
        'category': category,
        'news_list': news_list,
    }
    return render(request, 'news/category_detail.html', context)


def news_detail(request, slug):
    """
    Сторінка конкретної новини.
    """
    news = get_object_or_404(News, slug=slug)
    
    # Збільшуємо лічильник переглядів
    news.views += 1
    news.save(update_fields=['views'])
    
    # Отримуємо схожі новини з тієї ж категорії
    related_news = News.objects.filter(category=news.category).exclude(id=news.id)[:3]
    
    context = {
        'news': news,
        'related_news': related_news,
    }
    return render(request, 'news/news_detail.html', context)
