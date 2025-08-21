"""
Models for the Commercial Terms application.
"""

from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from decimal import Decimal


class DictionaryItem(models.Model):
    """
    Dictionary items for dropdown options across the application.
    """
    CATEGORY_CHOICES = [
        ('delivery_term', 'Delivery Term'),
        ('delivery_point', 'Delivery Point'),
        ('packaging', 'Packaging'),
        ('transport_mode', 'Transport Mode'),
        ('assay_method', 'Assay Method'),
        ('payment_method', 'Payment Method'),
        ('currency', 'Currency'),
        ('surveyor', 'Surveyor'),
    ]
    
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    value = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    sort_order = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'sort_order', 'value']
        unique_together = ['category', 'value']
        verbose_name = 'Dictionary Item'
        verbose_name_plural = 'Dictionary Items'
    
    def __str__(self):
        return f"{self.get_category_display()}: {self.value}"


class CommercialTerm(models.Model):
    """
    Main model for storing commercial terms data.
    """
    # Delivery & Shipment
    delivery_term = models.ForeignKey(
        DictionaryItem,
        on_delete=models.CASCADE,
        related_name='delivery_terms',
        limit_choices_to={'category': 'delivery_term'}
    )
    delivery_point = models.CharField(max_length=200)
    packaging = models.ForeignKey(
        DictionaryItem,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='packaging_options',
        limit_choices_to={'category': 'packaging'}
    )
    transport_mode = models.ForeignKey(
        DictionaryItem,
        on_delete=models.CASCADE,
        related_name='transport_modes',
        limit_choices_to={'category': 'transport_mode'}
    )
    shipment_start = models.DateField()
    shipment_end = models.DateField()
    inland_freight_buyer = models.BooleanField(default=False)
    shipments_evenly = models.BooleanField(default=True)
    
    # Assay & Quality
    assay_file = models.FileField(upload_to='assay_files/', null=True, blank=True)
    typical_assay_zn = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01')), MaxValueValidator(Decimal('100.00'))]
    )
    typical_assay_pb = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01')), MaxValueValidator(Decimal('100.00'))]
    )
    typical_assay_cu = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01')), MaxValueValidator(Decimal('100.00'))]
    )
    typical_assay_ag = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    material_complies_china = models.BooleanField(default=True)
    assay_method = models.ForeignKey(
        DictionaryItem,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='assay_methods',
        limit_choices_to={'category': 'assay_method'}
    )
    
    # Pricing & Charges
    treatment_charge = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    refining_charge_ag = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal('0.01'))]
    )
    
    # Additional Terms
    no_transportation_credit = models.BooleanField(default=True)
    no_other_payables = models.BooleanField(default=True)
    no_other_deductions = models.BooleanField(default=False)
    custom_clauses = models.JSONField(default=list, blank=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Commercial Term'
        verbose_name_plural = 'Commercial Terms'
    
    def __str__(self):
        return f"Commercial Terms - {self.delivery_point} ({self.created_at.strftime('%Y-%m-%d')})"
    
    @property
    def shipment_period_days(self):
        """Calculate the shipment period in days."""
        return (self.shipment_end - self.shipment_start).days
    
    @property
    def has_ai_suggestions(self):
        """Check if there are AI suggestions for this commercial term."""
        return self.treatment_charge > 325 or self.refining_charge_ag > 4.50


class AISuggestion(models.Model):
    """
    Model for storing AI suggestions and feedback.
    """
    SUGGESTION_TYPES = [
        ('tc_warning', 'Treatment Charge Warning'),
        ('rc_suggestion', 'Refining Charge Suggestion'),
        ('validation', 'Validation Alert'),
        ('general', 'General Suggestion'),
    ]
    
    commercial_term = models.ForeignKey(
        CommercialTerm,
        on_delete=models.CASCADE,
        related_name='ai_suggestions'
    )
    suggestion_type = models.CharField(max_length=20, choices=SUGGESTION_TYPES)
    title = models.CharField(max_length=200)
    message = models.TextField()
    suggested_value = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )
    is_accepted = models.BooleanField(default=False)
    is_dismissed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'AI Suggestion'
        verbose_name_plural = 'AI Suggestions'
    
    def __str__(self):
        return f"{self.get_suggestion_type_display()}: {self.title}"


class ProcessingTask(models.Model):
    """
    Model for tracking background processing tasks.
    """
    TASK_STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    
    task_id = models.CharField(max_length=255, unique=True)
    commercial_term = models.ForeignKey(
        CommercialTerm,
        on_delete=models.CASCADE,
        related_name='processing_tasks'
    )
    status = models.CharField(max_length=20, choices=TASK_STATUS_CHOICES, default='pending')
    result = models.JSONField(default=dict, blank=True)
    error_message = models.TextField(blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Processing Task'
        verbose_name_plural = 'Processing Tasks'
    
    def __str__(self):
        return f"Task {self.task_id} - {self.get_status_display()}" 