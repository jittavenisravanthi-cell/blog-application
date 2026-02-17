from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User
from django.urls import reverse
from ckeditor.fields import RichTextField
from django.utils.translation import gettext_lazy as _

class Category(models.Model):
    name = models.CharField(_('name'), max_length=100)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('blog-home')

    class Meta:
        verbose_name = _('category')
        verbose_name_plural = _('categories')

class Post(models.Model):
    title = models.CharField(_('title'), max_length=100)
    content = RichTextField(_('content'))
    date_posted = models.DateTimeField(_('date posted'), default=timezone.now)
    author = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name=_('author'))
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('category'))
    image = models.ImageField(_('image'), upload_to='post_images/', blank=True, null=True)
    likes = models.ManyToManyField(User, related_name='blog_posts', blank=True, verbose_name=_('likes'))
    views_count = models.PositiveIntegerField(_('views count'), default=0)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('post-detail', kwargs={'pk': self.pk})

    def total_likes(self):
        return self.likes.count()

    class Meta:
        verbose_name = _('post')
        verbose_name_plural = _('posts')

class Comment(models.Model):
    post = models.ForeignKey(Post, related_name='comments', on_delete=models.CASCADE, verbose_name=_('post'))
    name = models.CharField(_('name'), max_length=100)
    body = models.TextField(_('body'))
    date_added = models.DateTimeField(_('date added'), auto_now_add=True)

    def __str__(self):
        return f'Comment by {self.name} on {self.post}'

    class Meta:
        verbose_name = _('comment')
        verbose_name_plural = _('comments')

class ContactMessage(models.Model):
    name = models.CharField(_('name'), max_length=100)
    email = models.EmailField(_('email'))
    subject = models.CharField(_('subject'), max_length=100)
    message = models.TextField(_('message'))
    date_sent = models.DateTimeField(_('date sent'), auto_now_add=True)

    def __str__(self):
        return f"Message from {self.name} - {self.subject}"

    class Meta:
        verbose_name = _('contact message')
        verbose_name_plural = _('contact messages')
