import React, { useState, useEffect } from 'react';
import { Controller } from 'react-hook-form';

interface PricingChargesSectionProps {
  control: any;
  errors: any;
  setValue: any;
}

const PricingChargesSection: React.FC<PricingChargesSectionProps> = ({
  control,
  errors,
  setValue
}) => {
  const [tcSuggestion, setTcSuggestion] = useState<string | null>(null);
  const [rcSuggestion, setRcSuggestion] = useState<string | null>(null);

  const checkTCSuggestion = (value: number) => {
    if (value > 325) {
      setTcSuggestion('Industry average TC for Lead: $310-$325/dmt');
    } else {
      setTcSuggestion(null);
    }
  };

  const checkRCSuggestion = (value: number) => {
    if (value > 4.50) {
      setRcSuggestion('Your RC is higher than average, adjust to $4.50?');
    } else {
      setRcSuggestion(null);
    }
  };

  return (
    <div className="card">
      <h2 className="card-title">Pricing & Charges</h2>
      
      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Treatment Charge (TC) *</label>
          <div className="input-with-unit">
            <Controller
              name="treatment_charge"
              control={control}
              rules={{ required: 'Treatment charge is required', min: 0.01 }}
              render={({ field }) => (
                <input
                  {...field}
                  type="number"
                  step="0.01"
                  min="0.01"
                  className={`form-input ${errors.treatment_charge ? 'error' : ''}`}
                  placeholder="e.g., 320.00"
                  onChange={(e) => {
                    const value = parseFloat(e.target.value);
                    field.onChange(value);
                    checkTCSuggestion(value);
                  }}
                />
              )}
            />
            <span className="unit">USD/dmt</span>
          </div>
          {tcSuggestion && (
            <div className="ai-suggestion">
              <span className="suggestion-icon">💡</span>
              <span className="suggestion-text">{tcSuggestion}</span>
            </div>
          )}
          {errors.treatment_charge && (
            <span className="error-message">{errors.treatment_charge.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Refining Charge for Ag (RC) *</label>
          <div className="input-with-unit">
            <Controller
              name="refining_charge_ag"
              control={control}
              rules={{ required: 'Refining charge is required', min: 0.01 }}
              render={({ field }) => (
                <input
                  {...field}
                  type="number"
                  step="0.01"
                  min="0.01"
                  className={`form-input ${errors.refining_charge_ag ? 'error' : ''}`}
                  placeholder="e.g., 5.00"
                  onChange={(e) => {
                    const value = parseFloat(e.target.value);
                    field.onChange(value);
                    checkRCSuggestion(value);
                  }}
                />
              )}
            />
            <span className="unit">USD/toz</span>
          </div>
          {rcSuggestion && (
            <div className="ai-suggestion">
              <span className="suggestion-icon">💡</span>
              <span className="suggestion-text">{rcSuggestion}</span>
              <div className="suggestion-actions">
                <button
                  type="button"
                  className="btn btn-secondary"
                  onClick={() => setValue('refining_charge_ag', 4.50)}
                >
                  Use Suggested
                </button>
                <button
                  type="button"
                  className="btn btn-secondary"
                  onClick={() => setRcSuggestion(null)}
                >
                  Keep Current
                </button>
              </div>
            </div>
          )}
          {errors.refining_charge_ag && (
            <span className="error-message">{errors.refining_charge_ag.message}</span>
          )}
        </div>
      </div>

      <div className="note">
        <p><strong>Note:</strong> Standard TC/RC for Pb/Ag based on last 5 deals. You can edit if needed.</p>
      </div>
    </div>
  );
};

export default PricingChargesSection; 