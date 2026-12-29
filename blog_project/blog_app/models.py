from django.db import models
from django.contrib.auth.models import User


# Create your models here.
# Создание таблиц

# blank=True - чтобы не заполнять в админ-панели
# null=True - чтобы в таблице БД можно было хранить NULL(пустые записи)


class Category(models.Model):
    name = models.CharField(max_length=30, unique=True, verbose_name="Название")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class FAQ(models.Model):
    question = models.CharField(max_length=40, unique=True, verbose_name='Вопрос')
    answer = models.TextField(verbose_name='Ответ')

    def __str__(self):
        return self.question

    class Meta:
        verbose_name = 'Вопрос-ответ'
        verbose_name_plural = 'Вопросы-ответы'


class Article(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name='Название')
    short_description = models.TextField(verbose_name='Краткое описание')
    full_description = models.TextField(blank=True, null=True, verbose_name='Полное описание')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    views_quantity = models.PositiveSmallIntegerField(default=0, verbose_name='Количество просмотров')
    photo = models.ImageField(upload_to='article/previews/', blank=True, null=True, verbose_name='Фото')
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name='Категория')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='Автор публикации')

    def get_photo(self):
        if self.photo:
            return self.photo.url
        return 'https://beyan.tm/no-post-photo.png'

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'


def generate_image_path(instance, filename):
    return f'article/gallery/{instance.article.id}/{filename}'


class ArticleImage(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name='Новость')
    image = models.ImageField(upload_to=generate_image_path, verbose_name='Фото')

    def __str__(self):
        return f'{self.article} ({self.image})'

    class Meta:
        verbose_name = 'Фото новости'
        verbose_name_plural = 'Фото новостей'


class ArticleComment(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, verbose_name='Новость')
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, verbose_name='Автор комментария')
    message = models.TextField(verbose_name='Текст комментария')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата написания комментария')

    def __str__(self):
        return f'{self.article} ({self.author})'

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

class ContactMessage(models.Model):
    name = models.CharField(max_length=50, verbose_name='Имя')
    email = models.CharField(max_length=60, verbose_name='Электронная почта')
    message = models.TextField(verbose_name='Текст обращения')

    def __str__(self):
        return f'{self.name} ({self.email})'

    class Meta:
        verbose_name = 'Обращение'
        verbose_name_plural = 'Обращения'


class ArticleViewsCount(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

class ArticleLike(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='likes')
    user = models.ManyToManyField(User, related_name='likes')


class ArticleDislike(models.Model):
    article = models.OneToOneField(Article, on_delete=models.CASCADE, related_name='dislikes')
    user = models.ManyToManyField(User, related_name='dislikes')