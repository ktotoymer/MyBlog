from http import HTTPStatus

from django.test import TestCase
from django.urls import reverse

# Create your tests here.
class GetPagesTestCase(TestCase):
    def setUp(self):
        "Инициализация перед выполнением каждого теста"

    def test_homepage(self):
        path = reverse('homepage')
        response = self.client.get(path)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def test_post(self):
        path = reverse('homepage')
        response = self.client.get(path)
        self.assertEqual(response.status_code, HTTPStatus.OK)

    def tearDown(self):
        "Действия после выполнения каждого теста"
