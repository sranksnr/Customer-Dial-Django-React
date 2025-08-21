"""
URL patterns for the Commercial Terms application.
"""

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    DictionaryItemViewSet, CommercialTermViewSet, 
    AISuggestionViewSet, ProcessingTaskViewSet
)

# Create router and register viewsets
router = DefaultRouter()
router.register(r'dictionaries', DictionaryItemViewSet, basename='dictionary')
router.register(r'commercial-terms', CommercialTermViewSet, basename='commercial-term')
router.register(r'ai-suggestions', AISuggestionViewSet, basename='ai-suggestion')
router.register(r'processing-tasks', ProcessingTaskViewSet, basename='processing-task')

app_name = 'commercial_terms'

urlpatterns = [
    path('', include(router.urls)),
] 