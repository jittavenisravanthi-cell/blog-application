import os
import django
from django.conf import settings
from django.test import Client
from django.urls import reverse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.conf import settings
client = Client()
settings.ALLOWED_HOSTS = ['*']

def inspect_page(name, url):
    print(f"\n--- {name.upper()} PAGE INSPECTION ({url}) ---")
    response = client.get(url)
    content = response.content.decode()
    if '{% trans' in content:
        print("FAILURE: Literal tags found in output!")
        for i, line in enumerate(content.splitlines()):
            if '{% trans' in line:
                print(f"Line {i}: {line.strip()}")
    else:
        print(f"SUCCESS: No literal tags found in {name}.")

inspect_page("About", "/about/")
inspect_page("Home", "/")
inspect_page("Register", "/register/")
inspect_page("Login", "/login/")

# Check post detail - need an existing post ID
from blog.models import Post
post = Post.objects.first()
if post:
    inspect_page("Post Detail", f"/post/{post.id}/")

print("\n--- BRANDING CHECK ---")
content = client.get('/about/').content.decode()
if 'DevBlog</a>' in content:
    print("DevBlog branding is plain text.")
if 'Join Our Community</a>' in content:
    print("Join Our Community is plain text.")
if 'Register</a>' in content:
    print("Register button is plain text.")
