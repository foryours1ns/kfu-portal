from django.test import TestCase
from django.urls import reverse


class CorePagesTests(TestCase):
    def test_home_page_opens_and_links_to_sections(self):
        response = self.client.get(reverse('core:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Между парами')
        self.assertContains(response, f'href="{reverse("places:list")}"')
        self.assertContains(response, f'href="{reverse("memes:list")}"')

    def test_unknown_url_returns_custom_404_page(self):
        response = self.client.get('/no-such-page-12345/')
        self.assertEqual(response.status_code, 404)
        self.assertContains(response, 'На часах 4:04', status_code=404)
        self.assertContains(response, f'href="{reverse("core:home")}"', status_code=404)
