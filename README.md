# CertProof Generator 🛡️

> **Prove Your Certifications. Beyond Just Theory.**

A web application that generates verifiable proof cards for your certifications, complete with QR codes and view tracking. Built as an AZ-900 showcase project.

![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat&logo=microsoftazure&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=flat&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=flat&logo=flask&logoColor=white)
![Version](https://img.shields.io/badge/Version-2.0.0-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 🎯 Project Overview

Anyone can claim certifications on LinkedIn. CertProof generates verifiable proof cards that recruiters can scan to verify your skills.

### Features

- ✅ Upload certification details with image support
- ✅ Generate beautiful proof cards with QR codes
- ✅ Download proof cards as PNG or PDF
- ✅ Unique shareable links for each certification
- ✅ View count tracking (like bit.ly for certs)
- ✅ Expiry date tracking and validation
- ✅ LinkedIn verification URL support
- ✅ Skills tagging and categorization
- ✅ Input sanitization and security enhancements
- ✅ Mobile-responsive design

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│         CERTPROOF GENERATOR ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│   User uploads       ┌──────────────┐      Generated Proof     │
│   cert details ─────▶│ Flask App    │─────▶ Card with QR       │
│                      │ (App Service)│      code + share link   │
│                      └──────┬───────┘                           │
│                             │                                   │
│         ┌───────────────────┼───────────────────┐              │
│         ▼                   ▼                   ▼              │
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐        │
│  │ Blob Storage│    │ Table       │    │ Static Web  │        │
│  │ (Images)    │    │ Storage     │    │ App (UI)    │        │
│  └─────────────┘    │ (Cert Data) │    └─────────────┘        │
│                     └─────────────┘                            │
└─────────────────────────────────────────────────────────────────┘
```

## 📊 AZ-900 Concepts Demonstrated

| AZ-900 Domain | Concepts Applied |
|---------------|------------------|
| **Cloud Concepts** | Shared responsibility, PaaS, scalability |
| **Azure Architecture** | App Service, Blob Storage, Table Storage, Regions |
| **Management & Governance** | Resource Groups, Tags, Cost Management, RBAC |
| **Security** | HTTPS/TLS, Managed Identity |

## 💰 Cost Analysis

| Resource | SKU | Monthly Cost |
|----------|-----|--------------|
| App Service | F1 (Free) | $0.00 |
| Blob Storage | LRS (5GB) | ~$0.02 |
| Table Storage | LRS | ~$0.01 |
| **Total** | | **< $1/month** |

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Azure CLI installed
- Azure Student Account (or Free Account)
- Git

### Local Development

```bash
# Clone the repository
git clone https://github.com/krpavantej-dev/CERT-PROOF-GENERATOR.git
cd CERT-PROOF-GENERATOR

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run locally
python app.py

# Visit http://localhost:5000
```

### Deploy to Azure

```bash
# Login to Azure
az login

# Run deployment script (Bash/Linux/Mac)
bash scripts/deploy-azure.sh

# Or deploy directly
az webapp up --name certproof --resource-group certproof-rg --location centralindia
```

**Note**: For Windows, you can use Git Bash, WSL, or run Azure CLI commands directly. See `AZURE_DEPLOYMENT_COMMANDS.txt` for all commands.

## 📁 Project Structure

```
cert-proof-generator/
├── app.py                    # Main Flask application
├── requirements.txt          # Python dependencies
├── .gitignore
├── README.md
│
├── services/                 # Business logic
│   ├── __init__.py
│   ├── qr_generator.py       # QR code generation
│   ├── card_generator.py     # Proof card generation
│   └── pdf_generator.py      # PDF generation
│
├── templates/                # HTML templates
│   ├── index.html            # Landing page
│   ├── upload.html           # Upload form
│   ├── proof.html            # Proof display page
│   ├── dashboard.html        # User dashboard
│   ├── 404.html
│   └── 500.html
│
├── static/
│   └── css/
│       └── style.css         # Styles
│
├── tests/                    # Unit tests
│   ├── __init__.py
│   └── test_app.py
│
├── scripts/                  # Deployment scripts
│   └── deploy-azure.sh       # Bash deployment script
│
├── docs/
│   └── diagrams/             # PlantUML diagrams
│       ├── 01-project-plan.puml
│       ├── 02-architecture.puml
│       ├── 03-sequence-upload.puml
│       ├── 04-sequence-verify.puml
│       ├── 05-component-design.puml
│       ├── 06-deployment-flow.puml
│       ├── 07-test-approach.puml
│       ├── 08-results-metrics.puml
│       └── 09-az900-mapping.puml
│
├── generate_diagrams.py      # PlantUML to PNG converter
│
└── .github/
    └── workflows/
        └── deploy.yml        # CI/CD pipeline
```

## 🧪 Running Tests

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run tests
pytest tests/ -v

# Run with coverage
pytest tests/ -v --cov=. --cov-report=html
```

## 📐 PlantUML Diagrams

Generate PNG images from PlantUML diagrams:

```bash
# Requires Java
python generate_diagrams.py
```

Diagrams are located in `docs/diagrams/`:
- Project Plan (Gantt chart)
- System Architecture
- Sequence Diagrams (Upload & Verify flows)
- Component Design
- Deployment Flow
- Test Approach
- Results Metrics
- AZ-900 Topic Mapping

## 🔗 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Landing page |
| `/upload` | GET | Upload form |
| `/proof/<id>` | GET | Proof display page |
| `/dashboard` | GET | User dashboard |
| `/api/health` | GET | Health check (returns v2.0.0) |
| `/api/certifications` | POST | Create certification |
| `/api/proofs/<id>` | GET | Get proof details |
| `/api/proofs/<id>/card` | GET | Download proof card (PNG) |
| `/api/proofs/<id>/pdf` | GET | Download proof card (PDF) |
| `/api/stats` | GET | Get statistics |

## 🚀 CI/CD Pipeline

The GitHub Actions workflow:
1. **Lint** - Check code quality with flake8
2. **Test** - Run pytest with coverage
3. **Build** - Package application
4. **Deploy** - Deploy to Azure App Service
5. **Verify** - Health check

## 📈 LinkedIn Post Template

```
I passed AZ-900. But certificates don't prove you can BUILD.

So I built CertProof - a tool that generates verifiable proof cards for certifications:

✅ Upload your cert → Get a proof card with QR code
✅ Share a unique link → Track how many viewed it
✅ Download card (PNG or PDF) → Add to resume or business cards
✅ LinkedIn verification → Link to your profile
✅ Skills tracking → Tag and categorize your certifications

Built 100% on Azure Free Tier to prove my AZ-900 is real, not just theory.

Try it: https://certproof-krpav-1213236.azurewebsites.net
GitHub: https://github.com/krpavantej-dev/CERT-PROOF-GENERATOR

AZ-900 concepts applied:
☁️ App Service (PaaS)
📦 Blob Storage
📊 Table Storage
🔒 HTTPS/TLS
💰 Cost optimization (<$1/month)

Theory + Practice = Real Skills 💪

#Azure #AZ900 #CloudComputing #Microsoft #Certifications
```

## 🧹 Cleanup

To delete all Azure resources:

```bash
az group delete --name certproof-rg --yes --no-wait
```

## 📚 Resources

- [Azure App Service Documentation](https://docs.microsoft.com/en-us/azure/app-service/)
- [Azure Storage Documentation](https://docs.microsoft.com/en-us/azure/storage/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [AZ-900 Exam Guide](https://docs.microsoft.com/en-us/certifications/exams/az-900)

## 📄 License

MIT License - feel free to use this project for your own learning!

---

**Built with ❤️ to prove that certifications can be practical, not just theoretical.**
