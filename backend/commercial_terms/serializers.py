"""
Serializers for the Commercial Terms application.
"""

from rest_framework import serializers
from .models import DictionaryItem, CommercialTerm, AISuggestion, ProcessingTask


class DictionaryItemSerializer(serializers.ModelSerializer):
    """Serializer for DictionaryItem model."""
    
    class Meta:
        model = DictionaryItem
        fields = ['id', 'category', 'value', 'description', 'is_active', 'sort_order']


class AISuggestionSerializer(serializers.ModelSerializer):
    """Serializer for AISuggestion model."""
    
    class Meta:
        model = AISuggestion
        fields = [
            'id', 'suggestion_type', 'title', 'message', 'suggested_value',
            'is_accepted', 'is_dismissed', 'created_at'
        ]
        read_only_fields = ['created_at']


class CommercialTermSerializer(serializers.ModelSerializer):
    """Serializer for CommercialTerm model."""
    
    delivery_term = DictionaryItemSerializer(read_only=True)
    delivery_term_id = serializers.IntegerField(write_only=True)
    packaging = DictionaryItemSerializer(read_only=True)
    packaging_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    transport_mode = DictionaryItemSerializer(read_only=True)
    transport_mode_id = serializers.IntegerField(write_only=True)
    assay_method = DictionaryItemSerializer(read_only=True)
    assay_method_id = serializers.IntegerField(write_only=True, required=False, allow_null=True)
    ai_suggestions = AISuggestionSerializer(many=True, read_only=True)
    
    class Meta:
        model = CommercialTerm
        fields = [
            'id', 'delivery_term', 'delivery_term_id', 'delivery_point',
            'packaging', 'packaging_id', 'transport_mode', 'transport_mode_id',
            'shipment_start', 'shipment_end', 'inland_freight_buyer', 'shipments_evenly',
            'assay_file', 'typical_assay_zn', 'typical_assay_pb', 'typical_assay_cu',
            'typical_assay_ag', 'material_complies_china', 'assay_method', 'assay_method_id',
            'treatment_charge', 'refining_charge_ag', 'no_transportation_credit',
            'no_other_payables', 'no_other_deductions', 'custom_clauses',
            'ai_suggestions', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at', 'ai_suggestions']
    
    def validate(self, data):
        """Custom validation for commercial terms."""
        # Validate shipment dates
        if data.get('shipment_start') and data.get('shipment_end'):
            if data['shipment_start'] >= data['shipment_end']:
                raise serializers.ValidationError(
                    "Shipment end date must be after shipment start date."
                )
        
        # Validate assay values
        assay_fields = ['typical_assay_zn', 'typical_assay_pb', 'typical_assay_cu', 'typical_assay_ag']
        for field in assay_fields:
            if data.get(field) is not None:
                if field in ['typical_assay_zn', 'typical_assay_pb', 'typical_assay_cu']:
                    if data[field] <= 0 or data[field] > 100:
                        raise serializers.ValidationError(
                            f"{field.replace('_', ' ').title()} must be between 0.01 and 100.00"
                        )
                elif field == 'typical_assay_ag' and data[field] <= 0:
                    raise serializers.ValidationError(
                        "Typical assay Ag must be greater than 0"
                    )
        
        return data
    
    def create(self, validated_data):
        """Create commercial term with AI suggestions."""
        commercial_term = CommercialTerm.objects.create(**validated_data)
        
        # Generate AI suggestions
        self._generate_ai_suggestions(commercial_term)
        
        return commercial_term
    
    def update(self, instance, validated_data):
        """Update commercial term and regenerate AI suggestions."""
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        # Regenerate AI suggestions
        self._generate_ai_suggestions(instance)
        
        return instance
    
    def _generate_ai_suggestions(self, commercial_term):
        """Generate AI suggestions based on commercial term data."""
        # Clear existing suggestions
        commercial_term.ai_suggestions.all().delete()
        
        suggestions = []
        
        # TC Warning
        if commercial_term.treatment_charge > 325:
            suggestions.append({
                'suggestion_type': 'tc_warning',
                'title': 'High Treatment Charge',
                'message': f'Your TC of ${commercial_term.treatment_charge} is above the market average of $310-$325/dmt. Consider reviewing this value.',
                'suggested_value': 320.00
            })
        
        # RC Suggestion
        if commercial_term.refining_charge_ag > 4.50:
            suggestions.append({
                'suggestion_type': 'rc_suggestion',
                'title': 'Refining Charge Suggestion',
                'message': f'Your RC of ${commercial_term.refining_charge_ag} is higher than the market average. Consider lowering to $4.50/toz.',
                'suggested_value': 4.50
            })
        
        # Create AI suggestions
        for suggestion_data in suggestions:
            AISuggestion.objects.create(
                commercial_term=commercial_term,
                **suggestion_data
            )


class CommercialTermListSerializer(serializers.ModelSerializer):
    """Simplified serializer for listing commercial terms."""
    
    delivery_term = DictionaryItemSerializer(read_only=True)
    transport_mode = DictionaryItemSerializer(read_only=True)
    has_ai_suggestions = serializers.ReadOnlyField()
    
    class Meta:
        model = CommercialTerm
        fields = [
            'id', 'delivery_term', 'delivery_point', 'transport_mode',
            'shipment_start', 'shipment_end', 'treatment_charge', 'refining_charge_ag',
            'has_ai_suggestions', 'created_at'
        ]
        read_only_fields = ['created_at']


class ProcessingTaskSerializer(serializers.ModelSerializer):
    """Serializer for ProcessingTask model."""
    
    class Meta:
        model = ProcessingTask
        fields = [
            'id', 'task_id', 'status', 'result', 'error_message',
            'started_at', 'completed_at', 'created_at'
        ]
        read_only_fields = ['created_at', 'started_at', 'completed_at']


class AISuggestionUpdateSerializer(serializers.ModelSerializer):
    """Serializer for updating AI suggestions."""
    
    class Meta:
        model = AISuggestion
        fields = ['is_accepted', 'is_dismissed']
    
    def update(self, instance, validated_data):
        """Update AI suggestion and apply changes if accepted."""
        instance.is_accepted = validated_data.get('is_accepted', instance.is_accepted)
        instance.is_dismissed = validated_data.get('is_dismissed', instance.is_dismissed)
        instance.save()
        
        # Apply suggested value if accepted
        if instance.is_accepted and instance.suggested_value:
            commercial_term = instance.commercial_term
            if instance.suggestion_type == 'tc_warning':
                commercial_term.treatment_charge = instance.suggested_value
            elif instance.suggestion_type == 'rc_suggestion':
                commercial_term.refining_charge_ag = instance.suggested_value
            commercial_term.save()
        
        return instance 