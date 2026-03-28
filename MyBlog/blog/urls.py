from django.urls import path

from . import views

urlpatterns = [
    path('', views.Homepage.as_view(), name='homepage'),
    path('post/<slug:slug>', views.ShowPost.as_view(), name='post'),
    path('category/<slug:slug>', views.Homepage.as_view(), {'filter_type': 'category'}, name='posts_by_category'),
    path('tags/<slug:slug>', views.Homepage.as_view(), {'filter_type': 'tag'}, name='posts_by_tag'),
    path('post/<slug:slug>/review/', views.PostReview.as_view(), name='review'),
]