from django.shortcuts import render, get_object_or_404
from django.views.generic import TemplateView, ListView, DetailView

from .models import Post, Category, Tag


# Create your views here.
class Homepage(ListView):
    model = Post
    template_name = 'blog/index.html'
    context_object_name = 'posts'
    paginate_by = 3

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Мой блог'
        context['categories'] = Category.objects.all()
        return context

    def get_queryset(self):
        return Post.objects.filter(is_published=True).select_related('category')

class ShowPost(DetailView):
    model = Post
    template_name = 'blog/post.html'
    context_object_name = 'post'
    slug_url_kwarg = 'slug'

    def get_queryset(self):
        return Post.objects.filter(category__slug=self.kwargs['category_slug'], tag__slug=self.kwargs['tag_slug'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = self.object.title
        return context

def posts_by_category(request, slug):
    category = get_object_or_404(Category, slug=slug)
    posts = Post.objects.filter(category=category).order_by('-time_create')
    return render(request, 'blog/index.html', {'posts': posts, 'category': category})

def posts_by_tag(request, slug):
    tag = get_object_or_404(Tag, slug=slug)
    posts = Post.objects.filter(tags=tag).order_by('-time_create')
    return render(request, 'blog/index.html', {'posts': posts, 'tag': tag})