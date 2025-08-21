"""
Views for the Commercial Terms application.
"""

from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from django.utils import timezone
from datetime import datetime

from .models import DictionaryItem, CommercialTerm, AISuggestion, ProcessingTask
from .serializers import (
    DictionaryItemSerializer, CommercialTermSerializer, CommercialTermListSerializer,
    AISuggestionSerializer, ProcessingTaskSerializer, AISuggestionUpdateSerializer
)
from .tasks import process_commercial_terms_task


class DictionaryItemViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for DictionaryItem model.
    Provides read-only access to dictionary items for dropdowns.
    """
    queryset = DictionaryItem.objects.filter(is_active=True)
    serializer_class = DictionaryItemSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category']
    search_fields = ['value', 'description']
    ordering_fields = ['sort_order', 'value']
    ordering = ['category', 'sort_order', 'value']
    
    @action(detail=False, methods=['get'])
    def categories(self, request):
        """Get all available categories."""
        categories = DictionaryItem.objects.values_list('category', flat=True).distinct()
        return Response(list(categories))
    
    @action(detail=False, methods=['get'])
    def by_category(self, request):
        """Get dictionary items by category."""
        category = request.query_params.get('category')
        if not category:
            return Response(
                {'error': 'Category parameter is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        items = self.queryset.filter(category=category)
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data)


class CommercialTermViewSet(viewsets.ModelViewSet):
    """
    ViewSet for CommercialTerm model.
    Provides full CRUD operations for commercial terms.
    """
    queryset = CommercialTerm.objects.filter(is_active=True)
    serializer_class = CommercialTermSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['delivery_term', 'transport_mode', 'material_complies_china']
    search_fields = ['delivery_point']
    ordering_fields = ['created_at', 'updated_at', 'treatment_charge', 'refining_charge_ag']
    ordering = ['-created_at']
    
    def get_serializer_class(self):
        """Return appropriate serializer class based on action."""
        if self.action == 'list':
            return CommercialTermListSerializer
        return CommercialTermSerializer
    
    @action(detail=True, methods=['post'])
    def submit_for_processing(self, request, pk=None):
        """Submit commercial terms for background processing."""
        commercial_term = self.get_object()
        
        # Create processing task
        task = ProcessingTask.objects.create(
            commercial_term=commercial_term,
            task_id=f"task_{commercial_term.id}_{int(timezone.now().timestamp())}",
            status='pending'
        )
        
        # Start background task
        process_commercial_terms_task.delay(task.task_id)
        
        serializer = ProcessingTaskSerializer(task)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=True, methods=['get'])
    def ai_suggestions(self, request, pk=None):
        """Get AI suggestions for a commercial term."""
        commercial_term = self.get_object()
        suggestions = commercial_term.ai_suggestions.filter(is_dismissed=False)
        serializer = AISuggestionSerializer(suggestions, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def apply_ai_suggestion(self, request, pk=None):
        """Apply an AI suggestion to the commercial term."""
        commercial_term = self.get_object()
        suggestion_id = request.data.get('suggestion_id')
        
        try:
            suggestion = commercial_term.ai_suggestions.get(id=suggestion_id)
        except AISuggestion.DoesNotExist:
            return Response(
                {'error': 'Suggestion not found'}, 
                status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = AISuggestionUpdateSerializer(
            suggestion, 
            data={'is_accepted': True}, 
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Suggestion applied successfully'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['get'])
    def validation_rules(self, request):
        """Get validation rules for the form."""
        rules = {
            'assay_ranges': {
                'zn': {'min': 0.01, 'max': 100.00},
                'pb': {'min': 0.01, 'max': 100.00},
                'cu': {'min': 0.01, 'max': 100.00},
                'ag': {'min': 0.01, 'max': 10000.00},
            },
            'pricing_limits': {
                'tc': {'min': 0.01, 'max': 1000.00},
                'rc': {'min': 0.01, 'max': 100.00},
            },
            'date_validation': {
                'min_shipment_period': 1,  # days
                'max_shipment_period': 365,  # days
            }
        }
        return Response(rules)
    
    @action(detail=False, methods=['post'])
    def validate_form(self, request):
        """Validate form data before submission."""
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            return Response({'valid': True, 'message': 'Form data is valid'})
        return Response(
            {'valid': False, 'errors': serializer.errors}, 
            status=status.HTTP_400_BAD_REQUEST
        )


class AISuggestionViewSet(viewsets.ModelViewSet):
    """
    ViewSet for AISuggestion model.
    Provides CRUD operations for AI suggestions.
    """
    queryset = AISuggestion.objects.all()
    serializer_class = AISuggestionSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['suggestion_type', 'is_accepted', 'is_dismissed']
    ordering_fields = ['created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        """Filter queryset based on commercial term if provided."""
        queryset = super().get_queryset()
        commercial_term_id = self.request.query_params.get('commercial_term_id')
        if commercial_term_id:
            queryset = queryset.filter(commercial_term_id=commercial_term_id)
        return queryset
    
    @action(detail=True, methods=['patch'])
    def accept(self, request, pk=None):
        """Accept an AI suggestion."""
        suggestion = self.get_object()
        serializer = AISuggestionUpdateSerializer(
            suggestion, 
            data={'is_accepted': True}, 
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Suggestion accepted successfully'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['patch'])
    def dismiss(self, request, pk=None):
        """Dismiss an AI suggestion."""
        suggestion = self.get_object()
        serializer = AISuggestionUpdateSerializer(
            suggestion, 
            data={'is_dismissed': True}, 
            partial=True
        )
        
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Suggestion dismissed successfully'})
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProcessingTaskViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for ProcessingTask model.
    Provides read-only access to processing tasks.
    """
    queryset = ProcessingTask.objects.all()
    serializer_class = ProcessingTaskSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['status']
    ordering_fields = ['created_at', 'started_at', 'completed_at']
    ordering = ['-created_at']
    
    @action(detail=True, methods=['get'])
    def status(self, request, pk=None):
        """Get the current status of a processing task."""
        task = self.get_object()
        return Response({
            'task_id': task.task_id,
            'status': task.status,
            'progress': self._calculate_progress(task),
            'result': task.result,
            'error_message': task.error_message
        })
    
    def _calculate_progress(self, task):
        """Calculate progress percentage for a task."""
        if task.status == 'pending':
            return 0
        elif task.status == 'processing':
            # Estimate progress based on time elapsed
            if task.started_at:
                elapsed = timezone.now() - task.started_at
                # Assume 15 seconds for completion
                progress = min(90, (elapsed.total_seconds() / 15) * 100)
                return int(progress)
            return 10
        elif task.status == 'completed':
            return 100
        elif task.status == 'failed':
            return 0
        return 0 