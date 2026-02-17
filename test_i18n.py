import sys
import os
import django
from django.conf import settings
from django.utils import translation

# Set output to utf-8
if sys.stdout.encoding != 'utf-8':
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

def test_translation(lang_code, string):
    with translation.override(lang_code):
        translated = translation.gettext(string)
        if translated != string:
            print(f"SUCCESS: {lang_code} translation found for '{string}'")
            try:
                print(f"  -> {translated}")
            except:
                print(f"  -> (Cannot print utf-8 characters in this terminal)")
        else:
            print(f"FAILURE: No {lang_code} translation found for '{string}'")

print("--- TRANSLATION TEST ---")
test_translation('te', 'Home')
test_translation('te', 'About')
test_translation('hi', 'Home')
test_translation('hi', 'About')
