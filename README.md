# Business Confirmation Flow - Open Mineral

A professional multi-step form application for traders to input and validate critical deal information before contract execution.

## 🎯 Project Overview

This application implements **Step 2: Commercial Terms** of the Business Confirmation Flow, featuring:

- **Delivery & Shipment** management with conditional logic
- **Assay & Quality** control with file upload simulation
- **Pricing & Charges** with AI-powered suggestions
- **Additional Terms** with configurable clauses
- **Mock AI Integration** for intelligent feedback
- **Background Processing** with Celery and Redis

## 🏗️ Architecture

```
├── frontend/                 # React TypeScript application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   │   ├── CommercialTermsForm.tsx
│   │   │   ├── DeliveryShipmentSection.tsx
│   │   │   ├── AssayQualitySection.tsx
│   │   │   ├── PricingChargesSection.tsx
│   │   │   ├── AdditionalTermsSection.tsx
│   │   │   └── AISuggestions.tsx
│   │   ├── pages/          # Page components
│   │   ├── hooks/          # Custom React hooks
│   │   ├── services/       # API services
│   │   └── types/          # TypeScript definitions
├── backend/                 # Django REST API
│   ├── api/                # API endpoints
│   ├── core/               # Core Django settings
│   ├── commercial_terms/   # Commercial terms app
│   │   ├── models.py       # Database models
│   │   ├── serializers.py  # DRF serializers
│   │   ├── views.py        # API views
│   │   ├── tasks.py        # Celery tasks
│   │   └── management/     # Django commands
│   └── utils/              # Utility functions
└── docker/                 # Docker configuration
```

## 🚀 Quick Start

### Prerequisites

- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Running with Docker (Recommended)

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd business-confirmation-flow
   ```

2. **Start the application**
   ```bash
   docker-compose up --build
   ```

3. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - Admin Panel: http://localhost:8000/admin
   - API Documentation: http://localhost:8000/swagger/

4. **Populate initial data**
   ```bash
   docker-compose exec backend python manage.py populate_dictionaries
   ```

### Local Development

1. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py populate_dictionaries
   python manage.py runserver
   ```

2. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm start
   ```

## 🎨 Features

### Step 2: Commercial Terms

#### Delivery & Shipment
- **Delivery Term**: DAP, FOB, CIF, EXW with dropdown selection
- **Delivery Point**: Location-based input with suggestions
- **Packaging**: Conditional options based on transport mode
  - Rail: Bulk, Big Bags, Containers
  - Ship: Bulk only
- **Transport Mode**: Rail, Ship, Truck
- **Shipment Period**: Date range picker with validation
- **Smart Toggles**: Inland freight and distribution options

#### Assay & Quality
- **File Upload**: Mock file processing with assay extraction
- **Typical Assay**: Auto-filled values (Zn, Pb, Cu, Ag) with validation
- **Quality Standards**: China import compliance toggle
- **Assay Method**: Letterhead exchange options

#### Pricing & Charges
- **Treatment Charge (TC)**: USD/dmt with market validation
- **Refining Charge (RC)**: USD/toz with AI suggestions
- **AI Feedback**: Market average comparisons and recommendations
- **Smart Suggestions**: Accept or reject AI recommendations

#### Additional Terms
- **Configurable Clauses**: Transportation credit, payables, deductions
- **Template System**: Industry-standard clause templates
- **Custom Clauses**: Add new clauses dynamically

## 🤖 AI Integration

The application includes a mock AI system that provides:

- **Market Analysis**: TC/RC comparisons with industry averages
- **Smart Suggestions**: Automated recommendations for pricing
- **Validation Alerts**: Warning messages for unusual values
- **Contextual Help**: Tooltips and guidance throughout the form

### AI Suggestions Examples:
- TC > $325: "Industry average TC for Lead: $310-$325/dmt"
- RC > $4.50: "Your RC is higher than average, adjust to $4.50?"

## 🗄️ Database Schema

### Core Models

```python
# Dictionary items for dropdowns
class DictionaryItem(models.Model):
    category = models.CharField(max_length=50)  # delivery_term, transport_mode, etc.
    value = models.CharField(max_length=200)
    is_active = models.BooleanField(default=True)
    sort_order = models.IntegerField(default=0)

# Commercial terms form data
class CommercialTerm(models.Model):
    delivery_term = models.ForeignKey(DictionaryItem, on_delete=models.CASCADE)
    delivery_point = models.CharField(max_length=200)
    packaging = models.ForeignKey(DictionaryItem, null=True, blank=True)
    transport_mode = models.ForeignKey(DictionaryItem, on_delete=models.CASCADE)
    shipment_start = models.DateField()
    shipment_end = models.DateField()
    inland_freight_buyer = models.BooleanField(default=False)
    shipments_evenly = models.BooleanField(default=True)
    # ... additional fields for assay, pricing, and terms
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the root directory:

```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite for development)
DATABASE_URL=sqlite:///db.sqlite3

# Redis
REDIS_URL=redis://localhost:6379/0
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 📊 API Documentation

### Endpoints

- `GET /api/dictionaries/` - Get all dictionary items
- `GET /api/dictionaries/?category=delivery_term` - Get items by category
- `POST /api/commercial-terms/` - Save commercial terms
- `GET /api/commercial-terms/{id}/ai_suggestions/` - Get AI recommendations
- `POST /api/commercial-terms/{id}/apply_ai_suggestion/` - Apply AI suggestion

### Example Usage

```bash
# Get delivery terms
curl http://localhost:8000/api/dictionaries/?category=delivery_term

# Save commercial terms
curl -X POST http://localhost:8000/api/commercial-terms/ \
  -H "Content-Type: application/json" \
  -d '{
    "delivery_term_id": 1,
    "delivery_point": "Alashankou",
    "transport_mode_id": 1,
    "shipment_start": "2023-12-01",
    "shipment_end": "2024-03-31",
    "treatment_charge": 320.00,
    "refining_charge_ag": 5.00
  }'
```

## 🎯 Business Logic

### Conditional Logic

1. **Transport Mode → Packaging Options**
   - Rail: Bulk, Big Bags, Containers
   - Ship: Bulk only

2. **AI Suggestions**
   - TC > $325: Warning about high treatment charge
   - RC > $4.50: Suggestion to lower refining charge

3. **Validation Rules**
   - Required fields validation
   - Date range validation (end > start)
   - Numeric value validation (assay percentages 0.01-100.00)

## 🚀 Deployment

### Production Setup

1. **Environment Configuration**
   ```bash
   export DEBUG=False
   export SECRET_KEY=your-production-secret
   export DATABASE_URL=your-production-db-url
   ```

2. **Docker Production**
   ```bash
   docker-compose -f docker-compose.prod.yml up --build
   ```

## 📝 Development Notes

### Key Features Implemented:

1. **Professional UI/UX**: Modern, responsive design with intuitive navigation
2. **Form Validation**: Comprehensive client and server-side validation
3. **AI Integration**: Mock AI suggestions with accept/reject functionality
4. **Background Processing**: Celery tasks for async processing
5. **Database Design**: Flexible dictionary system for dropdowns
6. **API Design**: RESTful API with proper serialization
7. **Testing**: Unit tests for models and API endpoints
8. **Documentation**: Comprehensive README and API docs

### Technical Stack:

- **Frontend**: React 18, TypeScript, React Hook Form, Axios
- **Backend**: Django 4.2, Django REST Framework, Celery, Redis
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Containerization**: Docker, Docker Compose
- **Testing**: Jest, Django Test Framework

## 📝 License

This project is created for Open Mineral test task purposes.

## 👨‍💻 Author

Created for Open Mineral Full Stack Developer position.

---

**Note**: This implementation focuses on Step 2 (Commercial Terms) as specified in the requirements. The application is designed to be easily extensible for additional steps in the future. 