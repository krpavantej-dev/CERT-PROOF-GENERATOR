# 🚀 Azure Setup Guide for CertProof

Complete guide to deploy CertProof to Azure. Perfect for AZ-900 showcase!

## 📋 Prerequisites

### 1. Azure Account
- **Option A**: Azure Student Account (FREE $100 credit) 
  - Sign up at: https://azure.microsoft.com/free/students/
  - Requires: `.edu` email or student verification
  
- **Option B**: Azure Free Account
  - Sign up at: https://azure.microsoft.com/free/
  - Includes: $200 credit for 30 days + free tier services

### 2. Install Azure CLI
```bash
# Windows
winget install -e --id Microsoft.AzureCLI

# macOS
brew install azure-cli

# Linux
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash

# Verify installation
az --version
```

### 3. Install Git (if not already installed)
```bash
# Windows
winget install -e --id Git.Git

# macOS/Linux
# Usually pre-installed, or use package manager
```

### 4. Python 3.10+ (Already have this ✅)

---

## 🎯 What You'll Get on Azure

| Azure Service | Purpose | Cost |
|--------------|---------|------|
| **App Service** | Hosts your Flask app | FREE (F1 tier) |
| **Storage Account** | Stores certificate images | ~$0.02/month |
| **Resource Group** | Organizes all resources | FREE |
| **Application Insights** | Monitoring (optional) | FREE tier available |

**Total Cost: < $1/month** 💰

---

## 🛠️ Step-by-Step Setup

### Step 1: Login to Azure

```bash
# Login to Azure
az login

# This will open browser - login with your Azure account
# Select your subscription if you have multiple
az account set --subscription "Your Subscription Name"
```

### Step 2: Choose Your App Name

Your app will be at: `https://YOUR-APP-NAME.azurewebsites.net`

**Important**: App name must be:
- Globally unique (no one else can use it)
- Lowercase letters and numbers only
- 2-60 characters
- No special characters

**Example**: `certproof-krpav-2024` or `mycertproof-dev`

### Step 3: Update Deployment Script (Optional)

Edit `scripts/deploy-azure.sh` and change these values:

```bash
RESOURCE_GROUP="certproof-rg"           # Can keep this
LOCATION="centralindia"                 # Central India region
APP_NAME="YOUR-UNIQUE-APP-NAME"         # ⚠️ CHANGE THIS!
APP_SERVICE_PLAN="certproof-plan"       # Can keep this
STORAGE_ACCOUNT="certproofstorage123"    # ⚠️ Must be globally unique!
```

**Storage account name rules**:
- 3-24 characters
- Lowercase letters and numbers only
- Globally unique

### Step 4: Run Deployment Script

```bash
# Navigate to project folder
cd /path/to/cert-proof-generator

# Run deployment script (takes ~5-10 minutes)
bash scripts/deploy-azure.sh
```

**Or deploy directly using Azure CLI** (recommended):
```bash
# See AZURE_DEPLOYMENT_COMMANDS.txt for all commands
az webapp up --name YOUR-APP-NAME --resource-group certproof-rg --location centralindia
```

**What the script does**:
1. ✅ Creates Resource Group
2. ✅ Creates App Service Plan (Free F1 tier)
3. ✅ Creates Web App with Python 3.11
4. ✅ Configures app settings
5. ✅ Creates Storage Account
6. ✅ Creates blob containers

### Step 5: Deploy Your Code

```bash
# Deploy code to Azure
az webapp up \
    --name YOUR-APP-NAME \
    --resource-group certproof-rg \
    --runtime "PYTHON:3.11" \
    --location centralindia
```

Or use the simpler command:
```bash
az webapp up --name YOUR-APP-NAME --resource-group certproof-rg --location centralindia
```

**This will**:
- Package your code
- Upload to Azure
- Install dependencies from `requirements.txt`
- Start your app

### Step 6: Set Environment Variables

```bash
# Set secret key for production
# Generate a key first
python -c "import secrets; print(secrets.token_hex(32))"

# Then set it (replace YOUR-KEY with the generated key)
az webapp config appsettings set \
    --name YOUR-APP-NAME \
    --resource-group certproof-rg \
    --settings SECRET_KEY="YOUR-KEY"
```

### Step 7: Verify Deployment

```bash
# Check app status
az webapp show --name YOUR-APP-NAME --resource-group certproof-rg --query state

# Open in browser
az webapp browse --name YOUR-APP-NAME --resource-group certproof-rg
```

Visit: `https://YOUR-APP-NAME.azurewebsites.net`

---

## 🔧 Manual Setup (Alternative)

If you prefer to set up manually via Azure Portal:

### 1. Create Resource Group
1. Go to https://portal.azure.com
2. Search "Resource groups"
3. Click "Create"
4. Name: `certproof-rg`
5. Region: `Central India` (or your preference)
6. Click "Review + create" → "Create"

### 2. Create App Service Plan
1. Search "App Service plans"
2. Click "Create"
3. Resource Group: `certproof-rg`
4. Name: `certproof-plan`
5. OS: **Linux**
6. Region: Same as resource group
7. Pricing tier: **Free F1** (Dev/Test)
8. Click "Review + create" → "Create"

### 3. Create Web App
1. Search "Web App"
2. Click "Create"
3. Resource Group: `certproof-rg`
4. Name: `YOUR-UNIQUE-APP-NAME`
5. Publish: **Code**
6. Runtime stack: **Python 3.11**
7. Operating System: **Linux**
8. Region: Same as resource group
9. App Service Plan: `certproof-plan`
10. Click "Review + create" → "Create"

### 4. Configure App Settings
1. Go to your Web App
2. Settings → Configuration
3. Application settings → New application setting
4. Add:
   - `FLASK_ENV` = `production`
   - `FLASK_DEBUG` = `false`
   - `SECRET_KEY` = `your-secret-key-here`
5. Click "Save"

### 5. Set Startup Command
1. Settings → General settings
2. Startup Command: `gunicorn --bind=0.0.0.0 --timeout 600 app:app`
3. Click "Save"

### 6. Deploy Code
1. Go to Deployment Center
2. Source: **Local Git** or **GitHub**
3. Follow the setup wizard

---

## 📦 What Gets Created

After deployment, you'll have:

```
Resource Group: certproof-rg
├── App Service Plan: certproof-plan (Free F1)
├── Web App: YOUR-APP-NAME.azurewebsites.net
└── Storage Account: certproofstorage123
    ├── Container: cert-images
    └── Container: proof-cards
```

---

## 🔐 Security Best Practices

### 1. Set Strong Secret Key
```bash
# Generate a secure key
python -c "import secrets; print(secrets.token_hex(32))"

# Set it in Azure
az webapp config appsettings set \
    --name YOUR-APP-NAME \
    --resource-group certproof-rg \
    --settings SECRET_KEY="generated-key-here"
```

### 2. Enable HTTPS (Automatic)
- Azure App Service provides HTTPS automatically
- Custom domain requires SSL certificate (paid)

### 3. Configure CORS (if needed)
```bash
az webapp cors add \
    --name YOUR-APP-NAME \
    --resource-group certproof-rg \
    --allowed-origins "https://yourdomain.com"
```

---

## 🔄 Continuous Deployment (Optional)

### GitHub Actions Setup

1. **Create Service Principal**:
```bash
SUBSCRIPTION_ID=$(az account show --query id -o tsv)
az ad sp create-for-rbac \
    --name "github-certproof" \
    --role contributor \
    --scopes "/subscriptions/$SUBSCRIPTION_ID/resourceGroups/certproof-rg" \
    --sdk-auth
```

2. **Add to GitHub Secrets**:
   - Go to your GitHub repo
   - Settings → Secrets and variables → Actions
   - Add new secret: `AZURE_CREDENTIALS`
   - Paste the JSON output from above

3. **Create GitHub Workflow** (see `.github/workflows/deploy.yml`)

---

## 📊 Monitoring & Logs

### View Application Logs
```bash
# Stream logs in real-time
az webapp log tail --name YOUR-APP-NAME --resource-group certproof-rg

# Download logs
az webapp log download --name YOUR-APP-NAME --resource-group certproof-rg
```

### Application Insights (Optional)
1. In Azure Portal, go to your Web App
2. Settings → Application Insights
3. Click "Turn on Application Insights"
4. Create new resource or use existing
5. Click "Apply"

---

## 💰 Cost Management

### Check Current Costs
```bash
# View cost analysis
az consumption usage list --start-date 2024-01-01 --end-date 2024-01-31
```

### Set Budget Alerts
1. Go to Azure Portal
2. Search "Cost Management + Billing"
3. Budgets → Add
4. Set monthly budget (e.g., $5)
5. Configure alerts

### Free Tier Limits
- **App Service F1**: 
  - 1 GB storage
  - 1 GB outbound data transfer/day
  - 60 minutes CPU/day
  
- **Storage Account**:
  - 5 GB LRS storage free
  - 20,000 read operations
  - 2,000 write operations

---

## 🐛 Troubleshooting

### App Won't Start
```bash
# Check logs
az webapp log tail --name YOUR-APP-NAME --resource-group certproof-rg

# Common issues:
# 1. Missing dependencies - check requirements.txt
# 2. Wrong Python version - ensure Python 3.11
# 3. Port binding - should be 0.0.0.0:8000
```

### 502 Bad Gateway
- Check startup command is correct
- Verify `gunicorn` is in `requirements.txt`
- Check app logs for errors

### Module Not Found
- Ensure all dependencies in `requirements.txt`
- Check Python version matches (3.11)
- Restart the app after adding dependencies

### Storage Account Issues
```bash
# List storage accounts
az storage account list --resource-group certproof-rg

# Get connection string
az storage account show-connection-string \
    --name YOUR-STORAGE-ACCOUNT \
    --resource-group certproof-rg
```

---

## 🧹 Cleanup (When Done)

### Delete Everything
```bash
# Delete entire resource group (deletes everything)
az group delete --name certproof-rg --yes --no-wait
```

### Delete Individual Resources
```bash
# Delete web app only
az webapp delete --name YOUR-APP-NAME --resource-group certproof-rg

# Delete storage account
az storage account delete --name YOUR-STORAGE-ACCOUNT --resource-group certproof-rg
```

---

## ✅ Verification Checklist

After deployment, verify:

- [ ] App loads at `https://YOUR-APP-NAME.azurewebsites.net`
- [ ] Homepage displays correctly
- [ ] Can create a certification proof
- [ ] QR code generates correctly
- [ ] Proof card downloads work
- [ ] Dashboard shows created proofs
- [ ] Health endpoint returns 200: `/api/health`
- [ ] HTTPS is enabled (check browser padlock)
- [ ] Logs are accessible

---

## 🎓 AZ-900 Concepts Demonstrated

This deployment showcases:

✅ **Cloud Concepts**
- IaaS vs PaaS (App Service is PaaS)
- Scalability (can scale up/down)
- High availability

✅ **Azure Architecture**
- Resource Groups
- App Service (PaaS)
- Storage Accounts
- Regions and availability zones

✅ **Management & Governance**
- Resource tagging
- Cost management
- RBAC (Role-Based Access Control)

✅ **Security**
- HTTPS/TLS encryption
- Managed identities
- Network security

---

## 📚 Additional Resources

- [Azure App Service Docs](https://docs.microsoft.com/azure/app-service/)
- [Azure CLI Reference](https://docs.microsoft.com/cli/azure/)
- [Flask on Azure](https://docs.microsoft.com/azure/app-service/quickstart-python)
- [AZ-900 Exam Guide](https://docs.microsoft.com/certifications/exams/az-900)

---

## 🆘 Need Help?

Common issues and solutions:

1. **"Name not available"** → Choose a different app name
2. **"Subscription not found"** → Run `az account list` and select correct one
3. **"Quota exceeded"** → Free tier has limits, wait or upgrade
4. **"Deployment failed"** → Check logs, verify `requirements.txt`

---

**Ready to deploy? Let's get your CertProof on Azure! 🚀**

