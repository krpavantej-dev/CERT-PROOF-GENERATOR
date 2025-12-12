# ✅ Azure Deployment Checklist

## 📋 Before You Start

### Required Accounts & Tools
- [ ] **Azure Account** 
  - [ ] Student account ($100 credit): https://azure.microsoft.com/free/students/
  - [ ] OR Free account ($200 credit): https://azure.microsoft.com/free/
  
- [ ] **Azure CLI** installed
  ```powershell
  winget install -e --id Microsoft.AzureCLI
  az --version  # Verify it works
  ```

- [ ] **Git** installed (if using GitHub)
  ```powershell
  winget install -e --id Git.Git
  ```

### Your Information
- [ ] **Azure Subscription** name/ID
- [ ] **Unique App Name** chosen (e.g., `certproof-krpav-2024`)
- [ ] **Unique Storage Account** name chosen (e.g., `certproofstorage123`)

---

## 🎯 Step-by-Step Checklist

### Step 1: Azure Login
- [ ] Run `az login`
- [ ] Browser opens → Login with Azure account
- [ ] Verify login: `az account show`
- [ ] Note your subscription ID

### Step 2: Configure Deployment Script
- [ ] Open `scripts/deploy-azure.ps1`
- [ ] Change `$APP_NAME` (line 10) to your unique name
- [ ] Change `$STORAGE_ACCOUNT` (line 12) to unique name
- [ ] Optionally change `$LOCATION` (line 9) if preferred

### Step 3: Run Deployment Script
- [ ] Navigate to project folder
- [ ] Run: `.\scripts\deploy-azure.ps1`
- [ ] Wait for completion (~5-10 minutes)
- [ ] Script creates:
  - [ ] Resource Group
  - [ ] App Service Plan (Free F1)
  - [ ] Web App
  - [ ] Storage Account
  - [ ] Blob Containers

### Step 4: Deploy Code
- [ ] Run: `az webapp up --name YOUR-APP-NAME --resource-group certproof-rg`
- [ ] Wait for deployment (~2-3 minutes)
- [ ] Verify no errors in output

### Step 5: Configure App Settings
- [ ] Set SECRET_KEY:
  ```powershell
  az webapp config appsettings set `
    --name YOUR-APP-NAME `
    --resource-group certproof-rg `
    --settings SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
  ```

- [ ] Verify settings:
  ```powershell
  az webapp config appsettings list --name YOUR-APP-NAME --resource-group certproof-rg
  ```

### Step 6: Test Your App
- [ ] Open: `https://YOUR-APP-NAME.azurewebsites.net`
- [ ] Verify homepage loads
- [ ] Test creating a proof
- [ ] Verify QR code generates
- [ ] Test downloading proof card (PNG)
- [ ] Test downloading proof card (PDF)
- [ ] Check dashboard works
- [ ] Test health endpoint: `/api/health`

### Step 7: Verify Logs (Optional)
- [ ] View logs: `az webapp log tail --name YOUR-APP-NAME --resource-group certproof-rg`
- [ ] Check for any errors
- [ ] Verify app is running correctly

---

## 🔐 Security Checklist

- [ ] SECRET_KEY is set (not using default)
- [ ] HTTPS is enabled (automatic with Azure)
- [ ] FLASK_DEBUG is set to `false` in production
- [ ] No sensitive data in code
- [ ] Environment variables used for secrets

---

## 📊 Monitoring Checklist

- [ ] App is accessible
- [ ] Health endpoint returns 200
- [ ] No errors in application logs
- [ ] Storage account is accessible
- [ ] Cost is within budget (< $1/month expected)

---

## 🚀 Optional Enhancements

### GitHub Actions CI/CD
- [ ] Create GitHub repository
- [ ] Push code to GitHub
- [ ] Create Service Principal:
  ```powershell
  az ad sp create-for-rbac --name "github-certproof" --role contributor --scopes /subscriptions/SUBSCRIPTION_ID/resourceGroups/certproof-rg --sdk-auth
  ```
- [ ] Add `AZURE_CREDENTIALS` to GitHub Secrets
- [ ] Update `.github/workflows/deploy-azure.yml` with your app name
- [ ] Push to trigger deployment

### Custom Domain (Paid)
- [ ] Purchase domain
- [ ] Add custom domain in Azure Portal
- [ ] Configure DNS records
- [ ] Enable SSL certificate

### Application Insights
- [ ] Enable in Azure Portal
- [ ] View metrics and logs
- [ ] Set up alerts

---

## 🧹 Cleanup (When Done Testing)

- [ ] Delete resource group: `az group delete --name certproof-rg --yes`
- [ ] Verify all resources deleted
- [ ] Check Azure billing to ensure no charges

---

## 📝 Important URLs

After deployment, save these:

- **App URL**: `https://YOUR-APP-NAME.azurewebsites.net`
- **Azure Portal**: https://portal.azure.com
- **Resource Group**: `certproof-rg`
- **App Service**: `YOUR-APP-NAME`
- **Storage Account**: `YOUR-STORAGE-ACCOUNT`

---

## 🆘 Troubleshooting Checklist

If something goes wrong:

- [ ] Check Azure Portal → Your App → Log stream
- [ ] Run: `az webapp log tail --name YOUR-APP-NAME --resource-group certproof-rg`
- [ ] Verify app name is correct
- [ ] Verify resource group exists: `az group list`
- [ ] Check subscription: `az account show`
- [ ] Verify requirements.txt has all dependencies
- [ ] Check Python version matches (3.11)
- [ ] Restart app: `az webapp restart --name YOUR-APP-NAME --resource-group certproof-rg`

---

## ✅ Final Verification

Before sharing your app:

- [ ] App loads without errors
- [ ] Can create certification proof
- [ ] QR code scans correctly
- [ ] Proof card downloads work (PNG & PDF)
- [ ] Dashboard displays proofs
- [ ] Dark mode toggle works
- [ ] Mobile responsive
- [ ] All API endpoints work
- [ ] HTTPS is enabled (green padlock)
- [ ] No console errors in browser

---

## 🎓 AZ-900 Concepts Demonstrated

Your deployment showcases:

- [x] **PaaS (Platform as a Service)** - App Service
- [x] **Resource Groups** - Organization
- [x] **Scalability** - Can scale up/down
- [x] **Cost Optimization** - Using free tier
- [x] **HTTPS/TLS** - Security
- [x] **Blob Storage** - File storage
- [x] **Monitoring** - Logs and metrics
- [x] **Deployment** - CI/CD ready

---

**Ready to deploy? Follow the checklist above! 🚀**

For detailed instructions, see:
- [QUICK_START_AZURE.md](QUICK_START_AZURE.md) - 5-minute quick start
- [AZURE_SETUP.md](AZURE_SETUP.md) - Complete detailed guide

