import React from 'react';

interface AISuggestion {
  id: number;
  suggestion_type: string;
  title: string;
  message: string;
  suggested_value?: number;
  is_accepted: boolean;
  is_dismissed: boolean;
}

interface AISuggestionsProps {
  suggestions: AISuggestion[];
  onAccept: (suggestionId: number) => void;
  onDismiss: (suggestionId: number) => void;
}

const AISuggestions: React.FC<AISuggestionsProps> = ({
  suggestions,
  onAccept,
  onDismiss
}) => {
  const getSuggestionIcon = (type: string) => {
    switch (type) {
      case 'tc_warning':
        return '⚠️';
      case 'rc_suggestion':
        return '💡';
      case 'validation':
        return '🔍';
      default:
        return '💡';
    }
  };

  const getSuggestionClass = (type: string) => {
    switch (type) {
      case 'tc_warning':
        return 'alert-warning';
      case 'rc_suggestion':
        return 'alert-info';
      case 'validation':
        return 'alert-error';
      default:
        return 'alert-info';
    }
  };

  return (
    <div className="card">
      <h2 className="card-title">AI Suggestions</h2>
      
      {suggestions.map((suggestion) => (
        <div
          key={suggestion.id}
          className={`alert ${getSuggestionClass(suggestion.suggestion_type)}`}
        >
          <div className="suggestion-header">
            <span className="suggestion-icon">
              {getSuggestionIcon(suggestion.suggestion_type)}
            </span>
            <span className="suggestion-title">{suggestion.title}</span>
          </div>
          
          <p className="suggestion-message">{suggestion.message}</p>
          
          {suggestion.suggested_value && (
            <div className="suggestion-value">
              <strong>Suggested Value:</strong> ${suggestion.suggested_value}
            </div>
          )}
          
          <div className="suggestion-actions">
            {!suggestion.is_accepted && !suggestion.is_dismissed && (
              <>
                <button
                  type="button"
                  className="btn btn-success"
                  onClick={() => onAccept(suggestion.id)}
                >
                  Accept Suggestion
                </button>
                <button
                  type="button"
                  className="btn btn-secondary"
                  onClick={() => onDismiss(suggestion.id)}
                >
                  Dismiss
                </button>
              </>
            )}
            
            {suggestion.is_accepted && (
              <span className="accepted-badge">✅ Accepted</span>
            )}
            
            {suggestion.is_dismissed && (
              <span className="dismissed-badge">❌ Dismissed</span>
            )}
          </div>
        </div>
      ))}
    </div>
  );
};

export default AISuggestions; 