import React from 'react';
import { Controller } from 'react-hook-form';
import './DeliveryShipmentSection.css';

interface DeliveryShipmentSectionProps {
  control: any;
  dictionaries: any;
  errors: any;
  transportMode?: number;
}

const DeliveryShipmentSection: React.FC<DeliveryShipmentSectionProps> = ({
  control,
  dictionaries,
  errors,
  transportMode
}) => {
  const getPackagingOptions = () => {
    if (!transportMode) return dictionaries.packaging || [];
    
    // Filter packaging options based on transport mode
    const transportModeItem = (dictionaries.transport_mode || []).find((item: any) => item.id === transportMode);
    if (transportModeItem?.value === 'Rail') {
      return (dictionaries.packaging || []).filter((item: any) => 
        ['Bulk', 'Big Bags', 'Containers'].includes(item.value)
      );
    } else if (transportModeItem?.value === 'Ship') {
      return (dictionaries.packaging || []).filter((item: any) => 
        item.value === 'Bulk'
      );
    }
    return dictionaries.packaging || [];
  };

  return (
    <div className="card">
      <h2 className="card-title">Delivery & Shipment</h2>
      
      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Delivery Term *</label>
          <Controller
            name="delivery_term_id"
            control={control}
            rules={{ required: 'Delivery term is required' }}
            render={({ field }) => (
              <select
                {...field}
                className={`form-select ${errors.delivery_term_id ? 'error' : ''}`}
                onChange={(e) => field.onChange(Number(e.target.value))}
              >
                <option value="">Select Delivery Term</option>
                {(dictionaries.delivery_term || []).map((item: any) => (
                  <option key={item.id} value={item.id}>
                    {item.value}
                  </option>
                ))}
              </select>
            )}
          />
          {errors.delivery_term_id && (
            <span className="error-message">{errors.delivery_term_id.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Delivery Point *</label>
          <Controller
            name="delivery_point"
            control={control}
            rules={{ required: 'Delivery point is required' }}
            render={({ field }) => (
              <input
                {...field}
                type="text"
                className={`form-input ${errors.delivery_point ? 'error' : ''}`}
                placeholder="e.g., Alashankou"
              />
            )}
          />
          {errors.delivery_point && (
            <span className="error-message">{errors.delivery_point.message}</span>
          )}
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Transport Mode *</label>
          <Controller
            name="transport_mode_id"
            control={control}
            rules={{ required: 'Transport mode is required' }}
            render={({ field }) => (
              <select
                {...field}
                className={`form-select ${errors.transport_mode_id ? 'error' : ''}`}
                onChange={(e) => field.onChange(Number(e.target.value))}
              >
                <option value="">Select Transport Mode</option>
                {(dictionaries.transport_mode || []).map((item: any) => (
                  <option key={item.id} value={item.id}>
                    {item.value}
                  </option>
                ))}
              </select>
            )}
          />
          {errors.transport_mode_id && (
            <span className="error-message">{errors.transport_mode_id.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Packaging (Optional)</label>
          <Controller
            name="packaging_id"
            control={control}
            render={({ field }) => (
              <select
                {...field}
                className="form-select"
                onChange={(e) => field.onChange(e.target.value ? Number(e.target.value) : undefined)}
              >
                <option value="">Select Packaging</option>
                {getPackagingOptions().map((item: any) => (
                  <option key={item.id} value={item.id}>
                    {item.value}
                  </option>
                ))}
              </select>
            )}
          />
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Shipment Start Date *</label>
          <Controller
            name="shipment_start"
            control={control}
            rules={{ required: 'Shipment start date is required' }}
            render={({ field }) => (
              <input
                {...field}
                type="date"
                className={`form-input ${errors.shipment_start ? 'error' : ''}`}
              />
            )}
          />
          {errors.shipment_start && (
            <span className="error-message">{errors.shipment_start.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Shipment End Date *</label>
          <Controller
            name="shipment_end"
            control={control}
            rules={{ required: 'Shipment end date is required' }}
            render={({ field }) => (
              <input
                {...field}
                type="date"
                className={`form-input ${errors.shipment_end ? 'error' : ''}`}
              />
            )}
          />
          {errors.shipment_end && (
            <span className="error-message">{errors.shipment_end.message}</span>
          )}
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">
            <Controller
              name="inland_freight_buyer"
              control={control}
              render={({ field }) => (
                <label className="toggle-switch">
                  <input
                    {...field}
                    type="checkbox"
                    checked={field.value}
                    onChange={(e) => field.onChange(e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              )}
            />
            Inland freight will be borne by buyer
          </label>
        </div>

        <div className="form-group">
          <label className="form-label">
            <Controller
              name="shipments_evenly"
              control={control}
              render={({ field }) => (
                <label className="toggle-switch">
                  <input
                    {...field}
                    type="checkbox"
                    checked={field.value}
                    onChange={(e) => field.onChange(e.target.checked)}
                  />
                  <span className="slider"></span>
                </label>
              )}
            />
            Shipments distributed evenly across period
          </label>
        </div>
      </div>
    </div>
  );
};

export default DeliveryShipmentSection; 