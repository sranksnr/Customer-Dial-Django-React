"""
Django management command to populate dictionaries with initial data.
"""

from django.core.management.base import BaseCommand
from commercial_terms.models import DictionaryItem


class Command(BaseCommand):
    help = 'Populate dictionaries with initial data'

    def handle(self, *args, **options):
        self.stdout.write('Populating dictionaries...')

        # Delivery Terms
        delivery_terms = [
            {'value': 'DAP (Delivered at Place)', 'sort_order': 1},
            {'value': 'FOB (Free on Board)', 'sort_order': 2},
            {'value': 'CIF (Cost, Insurance and Freight)', 'sort_order': 3},
            {'value': 'EXW (Ex Works)', 'sort_order': 4},
        ]

        for term in delivery_terms:
            DictionaryItem.objects.get_or_create(
                category='delivery_term',
                value=term['value'],
                defaults={'sort_order': term['sort_order']}
            )

        # Delivery Points
        delivery_points = [
            {'value': 'Alashankou', 'sort_order': 1},
            {'value': 'Khorgos', 'sort_order': 2},
            {'value': 'Dostyk', 'sort_order': 3},
            {'value': 'Nur-Sultan', 'sort_order': 4},
            {'value': 'Almaty', 'sort_order': 5},
        ]

        for point in delivery_points:
            DictionaryItem.objects.get_or_create(
                category='delivery_point',
                value=point['value'],
                defaults={'sort_order': point['sort_order']}
            )

        # Transport Modes
        transport_modes = [
            {'value': 'Rail', 'sort_order': 1},
            {'value': 'Ship', 'sort_order': 2},
            {'value': 'Truck', 'sort_order': 3},
        ]

        for mode in transport_modes:
            DictionaryItem.objects.get_or_create(
                category='transport_mode',
                value=mode['value'],
                defaults={'sort_order': mode['sort_order']}
            )

        # Packaging Options
        packaging_options = [
            {'value': 'Bulk', 'sort_order': 1},
            {'value': 'Big Bags', 'sort_order': 2},
            {'value': 'Containers', 'sort_order': 3},
            {'value': 'Drums', 'sort_order': 4},
        ]

        for packaging in packaging_options:
            DictionaryItem.objects.get_or_create(
                category='packaging',
                value=packaging['value'],
                defaults={'sort_order': packaging['sort_order']}
            )

        # Assay Methods
        assay_methods = [
            {'value': 'Letterhead Exchange', 'sort_order': 1},
            {'value': 'Independent Laboratory', 'sort_order': 2},
            {'value': 'In-house Analysis', 'sort_order': 3},
        ]

        for method in assay_methods:
            DictionaryItem.objects.get_or_create(
                category='assay_method',
                value=method['value'],
                defaults={'sort_order': method['sort_order']}
            )

        self.stdout.write(
            self.style.SUCCESS('Successfully populated dictionaries')
        ) 