from django.test import TestCase, Client
from django.urls import reverse
from django.utils import translation

class InternationalizationTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_language_switch_en(self):
        # Test English
        response = self.client.get(reverse('blog-home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'lang="en"')

    def test_set_language_tamil(self):
        # Set language to Tamil via the built-in view
        response = self.client.post(
            reverse('set_language'),
            data={'language': 'ta', 'next': '/'},
            follow=True
        )
        self.assertEqual(response.status_code, 200)
        # Check if cookie is set
        self.assertEqual(self.client.cookies['django_language'].value, 'ta')
        # Check if the lang attribute in the rendered template is 'ta'
        self.assertContains(response, 'lang="ta"')
