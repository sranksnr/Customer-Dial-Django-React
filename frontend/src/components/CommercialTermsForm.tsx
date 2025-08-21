import React, { useState, useEffect } from 'react';
import { useForm, Controller } from 'react-hook-form';
import axios from 'axios';
import DeliveryShipmentSection from './DeliveryShipmentSection';
import AssayQualitySection from './AssayQualitySection';
import PricingChargesSection from './PricingChargesSection';
import AdditionalTermsSection from './AdditionalTermsSection';
import AISuggestions from './AISuggestions';
import './CommercialTermsForm.css';

interface CommercialTermsFormData {
  delivery_term_id: number;
  delivery_point: string;
  packaging_id?: number;
  transport_mode_id: number;
  shipment_start: string;
  shipment_end: string;
  inland_freight_buyer: boolean;
  shipments_evenly: boolean;
  typical_assay_zn?: number;
  typical_assay_pb?: number;
  typical_assay_cu?: number;
  typical_assay_ag?: number;
  material_complies_china: boolean;
  assay_method_id?: number;
  treatment_charge: number;
  refining_charge_ag: number;
  no_transportation_credit: boolean;
  no_other_payables: boolean;
  no_other_deductions: boolean;
  custom_clauses: string[];
}

const CommercialTermsForm: React.FC = () => {
  const [dictionaries, setDictionaries] = useState<any>({});
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [aiSuggestions, setAiSuggestions] = useState<any[]>([]);
  const [showSuggestions, setShowSuggestions] = useState(false);

  const { control, handleSubmit, watch, setValue, formState: { errors } } = useForm<CommercialTermsFormData>({
    defaultValues: {
      inland_freight_buyer: false,
      shipments_evenly: true,
      material_complies_china: true,
      no_transportation_credit: true,
      no_other_payables: true,
      no_other_deductions: false,
      custom_clauses: [],
    }
  });

  const transportMode = watch('transport_mode_id');

  useEffect(() => {
    fetchDictionaries();
  }, []);

  const fetchDictionaries = async () => {
    try {
      const categories = ['delivery_term', 'delivery_point', 'packaging', 'transport_mode', 'assay_method'];
      const dictData: any = {};

      for (const category of categories) {
        const response = await axios.get(`${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/api/dictionaries/?category=${category}`);
        // Handle paginated response from Django REST Framework
        const data = response.data;
        dictData[category] = Array.isArray(data) ? data : (data.results || []);
      }

      setDictionaries(dictData);
      setLoading(false);
    } catch (error) {
      console.error('Error fetching dictionaries:', error);
      // Set empty arrays as fallback
      const categories = ['delivery_term', 'delivery_point', 'packaging', 'transport_mode', 'assay_method'];
      const dictData: any = {};
      categories.forEach(category => {
        dictData[category] = [];
      });
      setDictionaries(dictData);
      setLoading(false);
    }
  };

  const onSubmit = async (data: CommercialTermsFormData) => {
    setSubmitting(true);
    try {
      const response = await axios.post(
        `${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/api/commercial-terms/`,
        data
      );

      // Fetch AI suggestions
      if (response.data.id) {
        const suggestionsResponse = await axios.get(
          `${process.env.REACT_APP_API_URL || 'http://localhost:8000'}/api/commercial-terms/${response.data.id}/ai_suggestions/`
        );
        setAiSuggestions(suggestionsResponse.data);
        setShowSuggestions(true);
      }

      alert('Commercial terms saved successfully!');
    } catch (error) {
      console.error('Error saving commercial terms:', error);
      alert('Error saving commercial terms. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) {
    return (
      <div className="loading-container">
        <div className="loading"></div>
        <p>Loading...</p>
      </div>
    );
  }

  return (
    <div className="commercial-terms-form">
      <form onSubmit={handleSubmit(onSubmit)}>
        <DeliveryShipmentSection
          control={control}
          dictionaries={dictionaries}
          errors={errors}
          transportMode={transportMode}
        />

        <AssayQualitySection
          control={control}
          dictionaries={dictionaries}
          errors={errors}
        />

        <PricingChargesSection
          control={control}
          errors={errors}
          setValue={setValue}
        />

        <AdditionalTermsSection
          control={control}
          errors={errors}
        />

        {showSuggestions && aiSuggestions.length > 0 && (
          <AISuggestions
            suggestions={aiSuggestions}
            onAccept={(suggestionId) => {
              // Handle accepting suggestion
              console.log('Accepting suggestion:', suggestionId);
            }}
            onDismiss={(suggestionId) => {
              // Handle dismissing suggestion
              console.log('Dismissing suggestion:', suggestionId);
            }}
          />
        )}

        <div className="form-actions">
          <button
            type="submit"
            className="btn btn-primary"
            disabled={submitting}
          >
            {submitting ? 'Saving...' : 'Save Commercial Terms'}
          </button>
        </div>
      </form>
    </div>
  );
};

export default CommercialTermsForm; 