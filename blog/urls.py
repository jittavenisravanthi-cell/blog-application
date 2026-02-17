from django.urls import path
from .views import (
    PostListView,
    PostDetailView,
    PostCreateView,
    PostUpdateView,
    PostDeleteView,
    UserPostListView,
    CategoryListView,
    CategoryCreateView,
    CategoryUpdateView,
    CategoryDeleteView,
    UserDashboardView,
    CategoryPostListView,
    like_post,
    add_comment,
    about,
    contact
)

urlpatterns = [
    path('', PostListView.as_view(), name='blog-home'),
    path('dashboard/', UserDashboardView.as_view(), name='blog-dashboard'),
    path('categories/', CategoryListView.as_view(), name='category-list'),
    path('category/new/', CategoryCreateView.as_view(), name='category-create'),
    path('category/<int:pk>/update/', CategoryUpdateView.as_view(), name='category-update'),
    path('category/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category-delete'),
    path('user/<str:username>', UserPostListView.as_view(), name='user-posts'),
    path('category/<str:category>', CategoryPostListView.as_view(), name='category-posts'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post-detail'),
    path('post/new/', PostCreateView.as_view(), name='post-create'),
    path('post/<int:pk>/update/', PostUpdateView.as_view(), name='post-update'),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='post-delete'),
    path('post/<int:pk>/like/', like_post, name='like-post'),
    path('post/<int:pk>/comment/', add_comment, name='add-comment'),
    path('contact/', contact, name='blog-contact'),
    path('about/', about, name='blog-about'),
]
