"""
App configuration for the Commercial Terms application.
"""

from django.apps import AppConfig


class CommercialTermsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'commercial_terms'
    verbose_name = 'Commercial Terms' 