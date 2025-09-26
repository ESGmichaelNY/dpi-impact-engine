# DPI Impact Claims Engine

## 🌍 Overview
The DPI Impact Claims Engine is a Digital Public Infrastructure system that connects local stakeholders with funding sources through validated environmental and social impact claims.

## 📁 Project Location
This project is located at: `/Users/michaelwillis/Projects/dpi-impact-engine/`

## 🎯 Key Features
- **Multi-source Data Ingestion**: Mobile apps, IoT sensors, CSV, APIs
- **Smart Validation**: ML-powered anomaly detection and fraud prevention  
- **Impact Translation**: Convert raw data to standardized claims (SDGs, GBF, carbon credits)
- **Automated Fund Allocation**: Match validated claims to appropriate funding mechanisms
- **Blockchain Integration**: Tamper-proof records and transparent fund flows
- **Community Governance**: DAO-style voting on claims legitimacy

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- PostgreSQL 14+ with PostGIS
- Docker & Docker Compose
- Redis

### Setup
```bash
# Navigate to project
cd /Users/michaelwillis/Projects/dpi-impact-engine

# Copy environment configuration
cp .env.example .env
# Edit .env with your configuration

# Install dependencies
pip install -r requirements.txt

# Start development server
python app/main.py
```

## 📊 Key Performance Indicators
- Claims validation rate: >90% automated
- Processing time: <5 minutes per claim
- Fund distribution accuracy: >95%
- Geographic coverage: 50+ countries
- Transaction cost reduction: >70%

## 🔗 API Documentation
Once the server is running, visit:
- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

## 📄 License
This project is licensed under the MIT License.
