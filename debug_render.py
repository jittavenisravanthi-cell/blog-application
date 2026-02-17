import os
import django
from django.conf import settings
from django.template.loader import render_to_string
from django.test import RequestFactory

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from blog.forms import ContactForm
from django.utils.translation import gettext as _

settings.ALLOWED_HOSTS = ['*']

factory = RequestFactory()
request = factory.get('/contact/')

context = {
    'form': ContactForm(),
    'title': _('Contact Us'),
}

try:
    content = render_to_string('blog/contact.html', context, request=request)
    print("Success!")
except Exception as e:
    import traceback
    traceback.print_exc()
