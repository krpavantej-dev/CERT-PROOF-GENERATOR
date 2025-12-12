#!/bin/bash
# =============================================================================
# CertProof Generator - Azure Deployment Script (Bash)
# Deploys to Azure App Service Free Tier
# Designed for Azure Student Account ($100 credit)
# =============================================================================

set -e

# Configuration - UPDATE THESE VALUES
RESOURCE_GROUP="certproof-rg"
LOCATION="centralindia"
APP_NAME="certproof"  # Will be: certproof.azurewebsites.net
APP_SERVICE_PLAN="certproof-plan"
STORAGE_ACCOUNT="certproofstorage"  # Must be globally unique, lowercase

echo "======================================================"
echo "  CertProof Generator - Azure Deployment"
echo "  AZ-900 Showcase Project"
echo "======================================================"
echo ""

# Check if logged in to Azure
echo "Checking Azure login status..."
if ! az account show &> /dev/null; then
    echo "Not logged in. Please login to Azure..."
    az login
fi
echo "✓ Logged in to Azure"
echo ""

# Step 1: Create Resource Group
echo "[1/7] Creating Resource Group..."
az group create \
    --name $RESOURCE_GROUP \
    --location $LOCATION \
    --tags project=certproof environment=production

# Step 2: Create App Service Plan (Free Tier)
echo "[2/7] Creating App Service Plan (Free Tier F1)..."
az appservice plan create \
    --name $APP_SERVICE_PLAN \
    --resource-group $RESOURCE_GROUP \
    --location $LOCATION \
    --sku F1 \
    --is-linux

# Step 3: Create Web App
echo "[3/7] Creating Web App..."
az webapp create \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --plan $APP_SERVICE_PLAN \
    --runtime "PYTHON:3.11"

# Step 4: Configure Web App Settings
echo "[4/7] Configuring App Settings..."
az webapp config appsettings set \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --settings \
        SCM_DO_BUILD_DURING_DEPLOYMENT=true \
        FLASK_ENV=production \
        FLASK_DEBUG=false

# Step 5: Set Startup Command
echo "[5/7] Setting Startup Command..."
az webapp config set \
    --name $APP_NAME \
    --resource-group $RESOURCE_GROUP \
    --startup-file "gunicorn --bind=0.0.0.0 --timeout 600 app:app"

# Step 6: Create Storage Account
echo "[6/7] Creating Storage Account..."
az storage account create \
    --name $STORAGE_ACCOUNT \
    --resource-group $RESOURCE_GROUP \
    --location $LOCATION \
    --sku Standard_LRS \
    --kind StorageV2

# Create blob containers
STORAGE_KEY=$(az storage account keys list \
    --account-name $STORAGE_ACCOUNT \
    --resource-group $RESOURCE_GROUP \
    --query "[0].value" -o tsv)

az storage container create \
    --name "cert-images" \
    --account-name $STORAGE_ACCOUNT \
    --account-key $STORAGE_KEY

az storage container create \
    --name "proof-cards" \
    --account-name $STORAGE_ACCOUNT \
    --account-key $STORAGE_KEY

# Step 7: Output information
SUBSCRIPTION_ID=$(az account show --query id -o tsv)

echo ""
echo "======================================================"
echo "  ✓ Deployment Complete!"
echo "======================================================"
echo ""
echo "App URL: https://$APP_NAME.azurewebsites.net"
echo ""
echo "Next Steps:"
echo "1. Deploy code: az webapp up --name $APP_NAME --resource-group $RESOURCE_GROUP"
echo "2. Or use GitHub Actions (see .github/workflows/deploy.yml)"
echo ""
echo "To create Service Principal for GitHub Actions, run:"
echo "az ad sp create-for-rbac --name 'github-certproof' --role contributor --scopes /subscriptions/$SUBSCRIPTION_ID/resourceGroups/$RESOURCE_GROUP --sdk-auth"
echo ""
echo "Estimated Monthly Cost:"
echo "  App Service (F1): \$0"
echo "  Storage (LRS):    ~\$0.02"
echo "  Total:            < \$1/month"
