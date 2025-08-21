"""
Admin configuration for the Commercial Terms application.
"""

from django.contrib import admin
from .models import DictionaryItem, CommercialTerm, AISuggestion, ProcessingTask


@admin.register(DictionaryItem)
class DictionaryItemAdmin(admin.ModelAdmin):
    """Admin configuration for DictionaryItem model."""
    list_display = ['category', 'value', 'is_active', 'sort_order', 'created_at']
    list_filter = ['category', 'is_active', 'created_at']
    search_fields = ['value', 'description']
    ordering = ['category', 'sort_order', 'value']
    list_editable = ['is_active', 'sort_order']


@admin.register(CommercialTerm)
class CommercialTermAdmin(admin.ModelAdmin):
    """Admin configuration for CommercialTerm model."""
    list_display = [
        'id', 'delivery_point', 'delivery_term', 'transport_mode', 
        'treatment_charge', 'refining_charge_ag', 'created_at'
    ]
    list_filter = [
        'delivery_term', 'transport_mode', 'material_complies_china',
        'inland_freight_buyer', 'shipments_evenly', 'created_at'
    ]
    search_fields = ['delivery_point']
    ordering = ['-created_at']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Delivery & Shipment', {
            'fields': (
                'delivery_term', 'delivery_point', 'packaging', 'transport_mode',
                'shipment_start', 'shipment_end', 'inland_freight_buyer', 'shipments_evenly'
            )
        }),
        ('Assay & Quality', {
            'fields': (
                'assay_file', 'typical_assay_zn', 'typical_assay_pb', 
                'typical_assay_cu', 'typical_assay_ag', 'material_complies_china', 'assay_method'
            )
        }),
        ('Pricing & Charges', {
            'fields': ('treatment_charge', 'refining_charge_ag')
        }),
        ('Additional Terms', {
            'fields': (
                'no_transportation_credit', 'no_other_payables', 
                'no_other_deductions', 'custom_clauses'
            )
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at', 'is_active'),
            'classes': ('collapse',)
        }),
    )


@admin.register(AISuggestion)
class AISuggestionAdmin(admin.ModelAdmin):
    """Admin configuration for AISuggestion model."""
    list_display = [
        'id', 'commercial_term', 'suggestion_type', 'title', 
        'is_accepted', 'is_dismissed', 'created_at'
    ]
    list_filter = ['suggestion_type', 'is_accepted', 'is_dismissed', 'created_at']
    search_fields = ['title', 'message']
    ordering = ['-created_at']
    readonly_fields = ['created_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('commercial_term')


@admin.register(ProcessingTask)
class ProcessingTaskAdmin(admin.ModelAdmin):
    """Admin configuration for ProcessingTask model."""
    list_display = [
        'task_id', 'commercial_term', 'status', 'started_at', 
        'completed_at', 'created_at'
    ]
    list_filter = ['status', 'created_at', 'started_at', 'completed_at']
    search_fields = ['task_id']
    ordering = ['-created_at']
    readonly_fields = ['task_id', 'created_at', 'started_at', 'completed_at']
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('commercial_term') 