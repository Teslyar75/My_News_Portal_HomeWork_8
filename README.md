# 🗞️ Новинний Портал

Django-додаток для відображення новин з категоріями, використанням наслідування шаблонів та Materialize CSS.

## 🎯 Особливості

### Основні вимоги (виконано):
- ✅ **Головна сторінка** з категоріями новин
- ✅ **Хедер та футер** (вкладені шаблони)
- ✅ **Футер з посиланням** на головну сторінку
- ✅ **Сторінка категорії** з картками новин (картинка, заголовок, "Читати далі")
- ✅ **Сторінка новини** (заголовок, картинка, повний текст)
- ✅ **Наслідування шаблонів** (base.html → сторінки)
- ✅ **Вкладені шаблони** (header.html, footer.html)
- ✅ **Статичні файли** (CSS, JavaScript, зображення)
- ✅ **Materialize CSS** для стилізації

### Додаткові можливості:
- 📊 Головні новини (featured)
- 🔢 Лічильник переглядів
- 🔗 Breadcrumbs навігація
- 📱 Адаптивний дизайн
- 🎨 Іконки Material Icons
- 🔍 Схожі новини

## 🚀 Встановлення та запуск

### 1. Встановити залежності

```bash
pip install -r requirements.txt
```

### 2. Створити міграції

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Завантажити тестові дані

```bash
python manage.py load_sample_data
```

Ця команда створить:
- 6 категорій (Технології, Спорт, Політика, Економіка, Культура, Наука)
- 10 новин з картинками та повним контентом

### 4. (Опціонально) Створити суперкористувача

```bash
python manage.py createsuperuser
```

### 5. Запустити сервер

```bash
python manage.py runserver
```

### 6. Відкрити у браузері

- **Головна сторінка**: http://127.0.0.1:8000/
- **Адмін-панель**: http://127.0.0.1:8000/admin/

## 📂 Структура проєкту

```
HomeWork_8_Portal_News/
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── news_portal/                    # Головний проєкт
│   ├── settings.py                 # Налаштування
│   ├── urls.py                     # Головні URLs
│   ├── wsgi.py
│   └── asgi.py
│
├── news/                           # Додаток новин
│   ├── models.py                   # Моделі Category та News
│   ├── views.py                    # Views для сторінок
│   ├── urls.py                     # URLs додатку
│   ├── admin.py                    # Адмін-панель
│   └── management/commands/
│       └── load_sample_data.py     # Команда для тестових даних
│
├── templates/                      # Шаблони
│   ├── base.html                   # Базовий шаблон (наслідування)
│   ├── includes/                   # Вкладені шаблони
│   │   ├── header.html            # Хедер
│   │   └── footer.html            # Футер
│   └── news/
│       ├── index.html             # Головна сторінка
│       ├── category_detail.html   # Сторінка категорії
│       └── news_detail.html       # Сторінка новини
│
├── static/                         # Статичні файли
│   ├── css/
│   │   └── style.css              # Власні стилі
│   └── js/
│       └── script.js              # JavaScript
│
└── media/                          # Завантажені файли
    └── news_images/                # Зображення новин
```

## 🎨 Використання шаблонів

### Наслідування шаблонів

**base.html** - базовий шаблон з header, footer та блоками:
```django
{% extends 'base.html' %}
{% block title %}Назва сторінки{% endblock %}
{% block content %}Контент{% endblock %}
```

### Вкладені шаблони

**includes/header.html** та **includes/footer.html**:
```django
{% include 'includes/header.html' %}
{% include 'includes/footer.html' %}
```

## 📊 Моделі

### Category (Категорія)
- `name` - назва категорії
- `slug` - URL slug
- `description` - опис
- `icon` - іконка Material Icons

### News (Новина)
- `title` - заголовок
- `slug` - URL slug
- `category` - зв'язок з категорією
- `image` - зображення
- `short_description` - короткий опис
- `content` - повний текст
- `author` - автор
- `published_at` - дата публікації
- `views` - кількість переглядів
- `is_featured` - головна новина

## 🎯 Сторінки додатку

### 1. Головна сторінка (/)
- Список категорій з іконками
- Головні новини (featured)
- Останні новини

### 2. Сторінка категорії (/category/slug/)
- Шапка категорії з описом
- Breadcrumbs навігація
- Картки новин (зображення, заголовок, короткий опис)
- Кнопка "Читати далі" для кожної новини

### 3. Сторінка новини (/news/slug/)
- Breadcrumbs навігація
- Заголовок
- Мета-інформація (категорія, автор, дата, перегляди)
- Зображення
- Повний текст новини
- Схожі новини з тієї ж категорії

## 🎨 Дизайн

### Materialize CSS
- Responsive grid система
- Card компоненти
- Навігація з мобільним меню
- Material Icons
- Готові стилі кнопок та форм

### Власні стилі
- Анімації hover ефектів
- Плавна прокрутка
- Адаптивні зображення
- Кастомні кольори

## 📸 Скріншоти

Для створення скріншотів:
1. Відкрийте http://127.0.0.1:8000/
2. Зробіть скріншоти:
   - Головної сторінки з категоріями
   - Сторінки категорії з новинами
   - Сторінки окремої новини
   - Мобільної версії

## 📦 Створення архіву для здачі

```bash
# Windows (PowerShell)
Compress-Archive -Path HomeWork_8_Portal_News\* -DestinationPath HomeWork_8_Portal_News.zip -Force

# Linux/Mac
cd ..
tar -czf HomeWork_8_Portal_News.tar.gz HomeWork_8_Portal_News/ --exclude='venv' --exclude='__pycache__' --exclude='*.pyc' --exclude='db.sqlite3'
```

**Важливо**: Архів НЕ повинен містити папку `venv`!

## 🛠️ Розробка

### Додавання нової категорії

1. Через адмін-панель: http://127.0.0.1:8000/admin/
2. Або програмно:
```python
Category.objects.create(
    name='Нова категорія',
    slug='new-category',
    description='Опис',
    icon='category'  # Material Icons
)
```

### Додавання новини

```python
News.objects.create(
    title='Заголовок',
    slug='news-slug',
    category=category,
    image='path/to/image.jpg',
    short_description='Короткий опис',
    content='Повний текст',
    author='Автор'
)
```

## 📚 Технології

- **Django 4.2+** - Web framework
- **Materialize CSS 1.0.0** - CSS framework
- **Material Icons** - Іконки
- **Pillow** - Обробка зображень
- **SQLite** - База даних

## ✅ Виконані вимоги завдання

1. ✅ Головна сторінка з категоріями
2. ✅ Хедер та футер (вкладені шаблони)
3. ✅ Футер з посиланням на головну
4. ✅ Сторінка категорії (картки з картинками, "Читати далі")
5. ✅ Сторінка новини (заголовок, картинка, текст)
6. ✅ Наслідування шаблонів (base.html)
7. ✅ Вкладені шаблони (includes/)
8. ✅ Статичні файли (CSS, JS)
9. ✅ Використання Materialize CSS

## 👤 Автор

Домашня робота №8 - Новинний Портал
