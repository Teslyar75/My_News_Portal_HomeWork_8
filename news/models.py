from django.db import models
from django.utils.text import slugify


class Category(models.Model):
    """
    Модель категорії новин.
    """
    name = models.CharField(max_length=100, unique=True, verbose_name='Назва категорії')
    slug = models.SlugField(max_length=100, unique=True, verbose_name='URL slug')
    description = models.TextField(blank=True, verbose_name='Опис категорії')
    icon = models.CharField(max_length=50, default='article', verbose_name='Іконка Material Icons')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата створення')
    
    class Meta:
        ordering = ['name']
        verbose_name = 'Категорія'
        verbose_name_plural = 'Категорії'
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('news:category_detail', kwargs={'slug': self.slug})


class News(models.Model):
    """
    Модель новини.
    """
    title = models.CharField(max_length=200, verbose_name='Заголовок')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL slug')
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='news',
        verbose_name='Категорія'
    )
    image = models.ImageField(upload_to='news_images/', verbose_name='Зображення')
    short_description = models.TextField(max_length=300, verbose_name='Короткий опис')
    content = models.TextField(verbose_name='Повний текст')
    author = models.CharField(max_length=100, default='Редакція', verbose_name='Автор')
    published_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата публікації')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата оновлення')
    views = models.IntegerField(default=0, verbose_name='Кількість переглядів')
    is_featured = models.BooleanField(default=False, verbose_name='Головна новина')
    
    class Meta:
        ordering = ['-published_at']
        verbose_name = 'Новина'
        verbose_name_plural = 'Новини'
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('news:news_detail', kwargs={'slug': self.slug})
