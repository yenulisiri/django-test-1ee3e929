from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculate_url = reverse('calculate')

    def test_get_endpoint(self):
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_addition(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_post_subtraction(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'subtract'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_post_multiplication(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'multiply'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 50.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_post_division(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.0)
        self.assertEqual(Calculation.objects.count(), 1)

    def test_post_division_by_zero(self):
        data = {'num1': 10.0, 'num2': 0.0, 'operation': 'divide'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_maintain_current_result(self):
        data1 = {'num1': 10.0, 'num2': 5.0, 'operation': 'add'}
        self.client.post(self.calculate_url, data1)
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.data['current_result'], 15.0)

        data2 = {'num1': 5.0, 'num2': 2.0, 'operation': 'multiply'}
        self.client.post(self.calculate_url, data2)
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.data['current_result'], 10.0) #result overwritten in APIView

    def test_clear_operation(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'add'}
        self.client.post(self.calculate_url, data)
        data_clear = {'operation': 'clear'}
        response = self.client.post(self.calculate_url, data_clear)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['current_result'], 0.0)
        response = self.client.get(self.calculate_url)
        self.assertEqual(response.data['current_result'], 0.0)

    def test_invalid_operation(self):
        data = {'num1': 10.0, 'num2': 5.0, 'operation': 'invalid'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_invalid_number_input(self):
        data = {'num1': 'abc', 'num2': 5.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_missing_parameters(self):
        data = {'num1': 10.0, 'operation': 'add'}
        response = self.client.post(self.calculate_url, data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)