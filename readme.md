# 📦 Proposion API
> AI-powered content management API using CrewAI agents for automated content analysis, generation, and validation with Azure OpenAI integration.

## 🚀 Features

- 🤖 AI Agents - Specialized CrewAI agents for content workflows
- Content Analysis - Intelligent content processing and validation
- 🌐 Azure Integration - OpenAI and Azure Search capabilities
- Data Orchestration - Automated content pipeline management
- ⚡ FastAPI Backend - High-performance REST API endpoints

## 📋 Prerequisites

Before you begin, ensure you have met the following requirements:

### Required Software:
- Python 3.9 or later
- Docker and Docker Compose
- Azure subscription with:
  - Azure OpenAI service
  - Azure Cognitive Search

### Required Dependencies:
- FastAPI (from api/requirements.txt)
- CrewAI (from crewai_app/requirements.txt)
- Azure SDK packages
- pytest for testing

### Optional but Recommended:
- Visual Studio Code with Python extension
- Azure CLI
- Postman or similar API testing tool

## 🔧 Installation

## 🔧 Installation

### Using Docker (Recommended)
```bash
# Clone the repository
git clone https://github.com/EYLatamSouth/beyondlabs-proposion-api
cd beyondlabs-proposion-api

# Build and start containers
docker compose up --build
```

### Manual Installation
```bash
# Clone and enter directory
git clone https://github.com/EYLatamSouth/beyondlabs-proposion-api
cd beyondlabs-proposion-api

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install API dependencies
pip install -r api/requirements.txt

# Install CrewAI dependencies
pip install -r crewai_app/requirements.txt

# Configure environment variables
cp .env.example .env
# Edit .env with your Azure credentials
```

## 💻 Usage

### Starting the API Server
```bash
# Using Docker
docker compose up

# Manual start
cd api
uvicorn main:app --reload --port 8000
```

### Running AI Agents
```bash
# Using Docker
docker compose up crewai

# Manual execution
python -m crewai_app.orchestrator
```

### Development Mode
```bash
# Start API with hot reload
uvicorn api.main:app --reload --port 8000

# Run tests
pytest tests/
```

## 🏗️ Project Structure

```
proposion-api/
├── 📁 api/                        # FastAPI application
│   ├── 📄 main.py                # API entry point
│   ├── 📄 config.py              # Configuration settings
│   ├── 📄 models.py              # Data models
│   └── 📄 requirements.txt       # API dependencies
├── 📁 azure_search_utils/         # Azure integration utilities
│   ├── 📄 openai_utils.py        # Azure OpenAI helpers
│   └── 📄 search_utils.py        # Azure Search helpers
├── 📁 crewai_app/                # AI Agents implementation
│   ├── 📁 agents/                # Specialized AI agents
│   │   ├── 📄 analysis_agent.py  # Content analysis agent
│   │   ├── 📄 content_generation_agent.py
│   │   ├── 📄 ingestion_agent.py
│   │   └── 📄 validation_agent.py
│   ├── 📄 orchestrator.py        # Agent workflow orchestration
│   ├── 📄 manager.py             # Agent management
│   ├── 📄 tasks.py               # Agent tasks definition
│   └── 📄 requirements.txt       # CrewAI dependencies
├── 📁 docker/                     # Docker configurations
│   ├── 📄 Dockerfile.api         # API container
│   └── 📄 Dockerfile.crewai      # CrewAI container
└── 📁 tests/                      # Test suite
    ├── 📁 test_api/              # API tests
    └── 📁 test_crewai/           # CrewAI tests
```

## ⚙️ Configuration

Create a `.env` file in the root directory with the following variables:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2023-05-15
AZURE_OPENAI_DEPLOYMENT=your_deployment_name

# Azure Cognitive Search
AZURE_SEARCH_SERVICE_ENDPOINT=https://your-search.search.windows.net
AZURE_SEARCH_ADMIN_KEY=your_search_admin_key
AZURE_SEARCH_INDEX_NAME=your_index_name

# API Configuration
API_PORT=8000
DEBUG_MODE=True
```

All environment variables are required for full functionality. The API will start without Azure credentials, but AI features will be disabled.

## 📚 API Documentation

The API provides Swagger/OpenAPI documentation at the following endpoints:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

### Key Endpoints:

#### Content Management
- `POST /content/analyze` - Analyze content using AI agents
- `POST /content/generate` - Generate new content
- `POST /content/validate` - Validate content quality

#### Agent Operations
- `GET /agents/status` - Check AI agents status
- `POST /agents/tasks` - Submit new tasks to agents

#### Azure Integration
- `POST /search` - Search content using Azure Cognitive Search
- `POST /embeddings` - Generate embeddings using Azure OpenAI

## 🧪 Testing

```bash
# Run all tests
pytest

# Run specific test suites
pytest tests/test_api/     # API tests only
pytest tests/test_crewai/  # CrewAI tests only

# Run with coverage
pytest --cov=api --cov=crewai_app tests/

# Generate coverage report
pytest --cov=api --cov=crewai_app tests/ --cov-report=html
```

### Test Structure
- `test_api/`: FastAPI endpoint tests
- `test_crewai/`: AI agent and orchestration tests

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

Made by **Beyondlabs**