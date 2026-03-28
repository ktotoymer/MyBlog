from random import choices

from django.db import models
from django.shortcuts import render
from django.template.defaultfilters import default
from django.urls import reverse

from django.conf import settings


# Create your models here.
class Post(models.Model):
    class Status(models.IntegerChoices):
        PUBLISHED = 1, 'Опубликовано'
        DRAFT = 0, "Черновик"

    title = models.CharField(max_length=100, blank=False, verbose_name='Заголовок')
    slug = models.SlugField(max_length=100, unique=True, db_index=True)
    content = models.TextField(blank=True, verbose_name='Содержание')
    category = models.ForeignKey('Category', on_delete=models.PROTECT, related_name='category', verbose_name='Категория')
    tag_post = models.ManyToManyField('Tag', related_name='tag_post', verbose_name='Теги')
    time_create = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')
    time_update = models.DateTimeField(auto_now=True, verbose_name='Время обновления')
    is_published = models.BooleanField(choices=tuple(map(lambda x: (bool(x[0]), x[1]), Status.choices)), default=Status.DRAFT, verbose_name='Статус')

    class Meta:
        verbose_name = 'Пост'
        verbose_name_plural = 'Посты'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post', kwargs={'slug' : self.slug})

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField()

    class Meta:
        verbose_name = 'Категорию'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('category', kwargs={'slug': self.slug})

class Tag(models.Model):
    name = models.CharField(max_length=30, blank=False)
    slug = models.SlugField(blank=False)

    class Meta:
        verbose_name = 'Тэг'
        verbose_name_plural = 'Тэги'

    def __str__(self):
        return self.name

class Review(models.Model):
    class Grade(models.IntegerChoices):
        ONE = 1, '1'
        TWO = 2, '2'
        THREE = 3, '3'
        FOUR = 4, '4'
        FIVE = 5, '5'

    name = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='review')
    title = models.CharField(max_length=30, blank=False, verbose_name='Заголовок', default='Без заголовка')
    content = models.TextField()
    grade = models.IntegerField(choices=Grade.choices, default=Grade.FIVE)
    post = models.ForeignKey('Post', on_delete=models.CASCADE, related_name='review')
    time_create = models.DateTimeField(auto_now_add=True, verbose_name='Время создания')

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return self.title