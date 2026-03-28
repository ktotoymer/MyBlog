from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.checks import messages
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, DetailView, CreateView

from .form import ReviewForm
from .models import Post, Category, Tag, Review


# Create your views here.
class Homepage(ListView):
    model = Post
    template_name = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by = 3

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.filter_obj = None

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Мой блог'
        context['categories'] = Category.objects.all()
        return context

    def get_queryset(self):
        queryset = Post.objects.filter(is_published=True).select_related('category')
        slug = self.kwargs.get('slug')
        filter_type = self.kwargs.get('filter_type')
        if filter_type == 'category':
            self.filter_obj = get_object_or_404(Category, slug=slug)
            queryset = queryset.filter(category=self.filter_obj)

        elif filter_type == 'tag':
            self.filter_obj = get_object_or_404(Tag, slug=slug)
            queryset = queryset.filter(tag_post=self.filter_obj)

        else:
            self.filter_obj = None  # главная страница

        return queryset.order_by('-time_create')

class ShowPost(DetailView):
    model = Post
    template_name = 'blog/post.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Post.objects.filter(slug=self.kwargs['slug'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.object.title
        context['reviews'] = self.object.review.all()
        return context


class PostReview(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'blog/review.html'
    success_url = reverse_lazy('homepage')

    def get_post(self):
        return get_object_or_404(Post, slug=self.kwargs['slug'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Написать комментарий'
        context['post'] = self.get_post()
        return context

    def form_valid(self, form):
        review = form.save(commit=False)

        review.post = self.get_post()
        review.name = self.request.user

        return super().form_valid(form)