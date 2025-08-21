import React, { useState } from 'react';
import { Controller } from 'react-hook-form';

interface AssayQualitySectionProps {
  control: any;
  dictionaries: any;
  errors: any;
}

const AssayQualitySection: React.FC<AssayQualitySectionProps> = ({
  control,
  dictionaries,
  errors
}) => {
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);

  const handleFileUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      setUploadedFile(file);
      // Mock assay extraction - in real app, this would be processed by backend
      // For now, we'll simulate extracting values
      setTimeout(() => {
        // Simulate auto-filling assay values
        console.log('File uploaded:', file.name);
      }, 1000);
    }
  };

  return (
    <div className="card">
      <h2 className="card-title">Assay & Quality</h2>
      
      <div className="form-group">
        <label className="form-label">Extract Assay from File</label>
        <input
          type="file"
          accept=".xlsx,.xls,.csv"
          onChange={handleFileUpload}
          className="form-input"
        />
        {uploadedFile && (
          <div className="file-info">
            <span>📎 {uploadedFile.name}</span>
            <button
              type="button"
              onClick={() => setUploadedFile(null)}
              className="btn btn-secondary"
              style={{ marginLeft: '10px', padding: '4px 8px', fontSize: '12px' }}
            >
              Remove
            </button>
          </div>
        )}
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Zn (%)</label>
          <Controller
            name="typical_assay_zn"
            control={control}
            rules={{ min: 0.01, max: 100 }}
            render={({ field }) => (
              <input
                {...field}
                type="number"
                step="0.01"
                min="0.01"
                max="100"
                className={`form-input ${errors.typical_assay_zn ? 'error' : ''}`}
                placeholder="e.g., 9.00"
              />
            )}
          />
          {errors.typical_assay_zn && (
            <span className="error-message">{errors.typical_assay_zn.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Pb (%)</label>
          <Controller
            name="typical_assay_pb"
            control={control}
            rules={{ min: 0.01, max: 100 }}
            render={({ field }) => (
              <input
                {...field}
                type="number"
                step="0.01"
                min="0.01"
                max="100"
                className={`form-input ${errors.typical_assay_pb ? 'error' : ''}`}
                placeholder="e.g., 65.00"
              />
            )}
          />
          {errors.typical_assay_pb && (
            <span className="error-message">{errors.typical_assay_pb.message}</span>
          )}
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">Cu (%)</label>
          <Controller
            name="typical_assay_cu"
            control={control}
            rules={{ min: 0.01, max: 100 }}
            render={({ field }) => (
              <input
                {...field}
                type="number"
                step="0.01"
                min="0.01"
                max="100"
                className={`form-input ${errors.typical_assay_cu ? 'error' : ''}`}
                placeholder="e.g., 0.20"
              />
            )}
          />
          {errors.typical_assay_cu && (
            <span className="error-message">{errors.typical_assay_cu.message}</span>
          )}
        </div>

        <div className="form-group">
          <label className="form-label">Ag (g/t)</label>
          <Controller
            name="typical_assay_ag"
            control={control}
            rules={{ min: 0.01 }}
            render={({ field }) => (
              <input
                {...field}
                type="number"
                step="0.01"
                min="0.01"
                className={`form-input ${errors.typical_assay_ag ? 'error' : ''}`}
                placeholder="e.g., 815.00"
              />
            )}
          />
          {errors.typical_assay_ag && (
            <span className="error-message">{errors.typical_assay_ag.message}</span>
          )}
        </div>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label className="form-label">
            <Controller
              name="material_complies_china"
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
            Material complies with China import standards
          </label>
        </div>

        <div className="form-group">
          <label className="form-label">Assay Method</label>
          <Controller
            name="assay_method_id"
            control={control}
            render={({ field }) => (
              <select
                {...field}
                className="form-select"
                onChange={(e) => field.onChange(e.target.value ? Number(e.target.value) : undefined)}
              >
                <option value="">Select Assay Method</option>
                {(dictionaries.assay_method || []).map((item: any) => (
                  <option key={item.id} value={item.id}>
                    {item.value}
                  </option>
                ))}
              </select>
            )}
          />
        </div>
      </div>
    </div>
  );
};

export default AssayQualitySection; 