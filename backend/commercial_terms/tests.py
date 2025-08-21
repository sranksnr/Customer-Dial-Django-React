"""
Tests for the Commercial Terms application.
"""

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import DictionaryItem, CommercialTerm


class DictionaryItemModelTest(TestCase):
    def setUp(self):
        self.delivery_term = DictionaryItem.objects.create(
            category='delivery_term',
            value='DAP (Delivered at Place)',
            sort_order=1
        )

    def test_dictionary_item_creation(self):
        self.assertEqual(self.delivery_term.category, 'delivery_term')
        self.assertEqual(self.delivery_term.value, 'DAP (Delivered at Place)')
        self.assertTrue(self.delivery_term.is_active)

    def test_dictionary_item_str(self):
        self.assertEqual(str(self.delivery_term), 'Delivery Term: DAP (Delivered at Place)')


class CommercialTermModelTest(TestCase):
    def setUp(self):
        self.delivery_term = DictionaryItem.objects.create(
            category='delivery_term',
            value='DAP (Delivered at Place)',
            sort_order=1
        )
        self.transport_mode = DictionaryItem.objects.create(
            category='transport_mode',
            value='Rail',
            sort_order=1
        )
        self.commercial_term = CommercialTerm.objects.create(
            delivery_term=self.delivery_term,
            delivery_point='Alashankou',
            transport_mode=self.transport_mode,
            shipment_start='2023-12-01',
            shipment_end='2024-03-31',
            treatment_charge=320.00,
            refining_charge_ag=5.00
        )

    def test_commercial_term_creation(self):
        self.assertEqual(self.commercial_term.delivery_point, 'Alashankou')
        self.assertEqual(self.commercial_term.treatment_charge, 320.00)
        self.assertTrue(self.commercial_term.is_active)

    def test_commercial_term_str(self):
        expected = f"Commercial Terms - Alashankou ({self.commercial_term.created_at.strftime('%Y-%m-%d')})"
        self.assertEqual(str(self.commercial_term), expected)


class DictionaryItemAPITest(APITestCase):
    def setUp(self):
        self.delivery_term = DictionaryItem.objects.create(
            category='delivery_term',
            value='DAP (Delivered at Place)',
            sort_order=1
        )

    def test_get_dictionaries(self):
        url = reverse('dictionary-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_get_dictionaries_by_category(self):
        url = reverse('dictionary-list')
        response = self.client.get(url, {'category': 'delivery_term'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['value'], 'DAP (Delivered at Place)')


class CommercialTermAPITest(APITestCase):
    def setUp(self):
        self.delivery_term = DictionaryItem.objects.create(
            category='delivery_term',
            value='DAP (Delivered at Place)',
            sort_order=1
        )
        self.transport_mode = DictionaryItem.objects.create(
            category='transport_mode',
            value='Rail',
            sort_order=1
        )

    def test_create_commercial_term(self):
        url = reverse('commercial-term-list')
        data = {
            'delivery_term_id': self.delivery_term.id,
            'delivery_point': 'Alashankou',
            'transport_mode_id': self.transport_mode.id,
            'shipment_start': '2023-12-01',
            'shipment_end': '2024-03-31',
            'treatment_charge': 320.00,
            'refining_charge_ag': 5.00
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CommercialTerm.objects.count(), 1) 