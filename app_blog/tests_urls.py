from django.test import TestCase
from django.urls import reverse, resolve
from django.utils import timezone

from .views import HomePageView, ArticleList, ArticleCategoryList, ArticleDetail
from .models import Category, Article


class HomeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cat = Category.objects.create(category='Innovations', slug='innovations')
        cls.article = Article.objects.create(
            title='Test Article',
            slug='test-article',
            pub_date=timezone.now(),
            category=cat,
        )

    def test_home_view_status_code(self):
        url = reverse('home')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)

    def test_home_url_resolves_home_view(self):
        view = resolve('/')
        self.assertEqual(view.func.view_class, HomePageView)

    def test_articles_list_view_status_code(self):
        url = reverse('articles-list')
        response = self.client.get(url)
        self.assertIn
