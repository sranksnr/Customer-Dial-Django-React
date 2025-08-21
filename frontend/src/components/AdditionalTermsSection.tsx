import React, { useState } from 'react';
import { Controller } from 'react-hook-form';

interface AdditionalTermsSectionProps {
  control: any;
  errors: any;
}

const AdditionalTermsSection: React.FC<AdditionalTermsSectionProps> = ({
  control,
  errors
}) => {
  const [customClauses, setCustomClauses] = useState<string[]>([]);
  const [newClause, setNewClause] = useState('');

  const addCustomClause = () => {
    if (newClause.trim()) {
      setCustomClauses([...customClauses, newClause.trim()]);
      setNewClause('');
    }
  };

  const removeCustomClause = (index: number) => {
    setCustomClauses(customClauses.filter((_, i) => i !== index));
  };

  return (
    <div className="card">
      <h2 className="card-title">Additional Terms</h2>
      
      <div className="form-group">
        <button type="button" className="btn btn-secondary">
          Edit Clauses
        </button>
      </div>

      <div className="clauses-section">
        <div className="form-group">
          <label className="form-label">
            <Controller
              name="no_transportation_credit"
              control={control}
              render={({ field }) => (
                <input
                  {...field}
                  type="checkbox"
                  checked={field.value}
                  onChange={(e) => field.onChange(e.target.checked)}
                  className="form-checkbox"
                />
              )}
            />
            No transportation credit to Buyer or Seller
          </label>
        </div>

        <div className="form-group">
          <label className="form-label">
            <Controller
              name="no_other_payables"
              control={control}
              render={({ field }) => (
                <input
                  {...field}
                  type="checkbox"
                  checked={field.value}
                  onChange={(e) => field.onChange(e.target.checked)}
                  className="form-checkbox"
                />
              )}
            />
            No other payables shall apply
          </label>
        </div>

        <div className="form-group">
          <label className="form-label">
            <Controller
              name="no_other_deductions"
              control={control}
              render={({ field }) => (
                <input
                  {...field}
                  type="checkbox"
                  checked={field.value}
                  onChange={(e) => field.onChange(e.target.checked)}
                  className="form-checkbox"
                />
              )}
            />
            No other deductions shall apply, subject to assay compliance
          </label>
        </div>
      </div>

      <div className="custom-clauses-section">
        <h3>Custom Clauses</h3>
        {customClauses.map((clause, index) => (
          <div key={index} className="custom-clause">
            <span>{clause}</span>
            <button
              type="button"
              onClick={() => removeCustomClause(index)}
              className="btn btn-secondary"
              style={{ marginLeft: '10px', padding: '4px 8px', fontSize: '12px' }}
            >
              Remove
            </button>
          </div>
        ))}
        
        <div className="add-clause-section">
          <input
            type="text"
            value={newClause}
            onChange={(e) => setNewClause(e.target.value)}
            placeholder="Enter custom clause..."
            className="form-input"
            style={{ marginRight: '10px' }}
          />
          <button
            type="button"
            onClick={addCustomClause}
            className="btn btn-primary"
          >
            Add Clause
          </button>
        </div>
      </div>
    </div>
  );
};

export default AdditionalTermsSection; 