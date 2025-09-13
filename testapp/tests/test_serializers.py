from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer

class SerializerTests(TestCase):
    def setUp(self):
        pass

    def test_serializer_valid_data(self):
        data = {
            'num1': 10.0,
            'num2': 5.0,
            'operation': '+',
            'result': 15.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_serializer_invalid_data(self):
        data = {
            'num1': 'invalid',
            'num2': 5.0,
            'operation': '+',
            'result': 15.0
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())