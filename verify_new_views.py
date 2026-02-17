import os
import django
from django.conf import settings
from django.test import Client
from django.urls import reverse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.conf import settings
settings.ALLOWED_HOSTS = ['*']

client = Client()

def test_url(name, url):
    print(f"Testing {name} ({url})...")
    try:
        response = client.get(url)
        print(f"  Status: {response.status_code}")
    except Exception as e:
        print(f"  FAILED: {e}")

test_url("Home", "/")
test_url("About", "/about/")
test_url("Contact", "/contact/")
test_url("Category List", "/categories/")
test_url("Dashboard (should redirect to login if not authenticated)", "/dashboard/")
