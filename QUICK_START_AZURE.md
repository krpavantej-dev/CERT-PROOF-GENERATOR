# ⚡ Quick Start: Deploy to Azure in 5 Minutes

## Prerequisites Checklist

- [ ] Azure account (Student or Free tier)
- [ ] Azure CLI installed (`az --version`)
- [ ] Git installed
- [ ] Python 3.10+ installed

## 🚀 5-Minute Deployment

### 1. Login to Azure (30 seconds)
```powershell
az login
```

### 2. Choose Your App Name (10 seconds)
Pick a unique name (will be `YOUR-NAME.azurewebsites.net`):
- Example: `certproof-krpav-2024`
- Must be globally unique
- Lowercase letters and numbers only

### 3. Update Script (30 seconds)
Edit `scripts/deploy-azure.ps1`:
```powershell
$APP_NAME = "YOUR-UNIQUE-NAME-HERE"        # Line 10
$STORAGE_ACCOUNT = "certproofstorage123"   # Line 12 (must be unique)
```

### 4. Run Deployment (3-5 minutes)
```powershell
.\scripts\deploy-azure.ps1
```

### 5. Deploy Code (1 minute)
```powershell
az webapp up --name YOUR-UNIQUE-NAME-HERE --resource-group certproof-rg
```

### 6. Set Secret Key (30 seconds)
```powershell
az webapp config appsettings set `
    --name YOUR-UNIQUE-NAME-HERE `
    --resource-group certproof-rg `
    --settings SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

### 7. Open Your App! 🎉
```powershell
az webapp browse --name YOUR-UNIQUE-NAME-HERE --resource-group certproof-rg
```

Or visit: `https://YOUR-UNIQUE-NAME-HERE.azurewebsites.net`

---

## ✅ That's It!

Your CertProof app is now live on Azure! 

**Next Steps:**
- Share your proof link on LinkedIn
- Customize the app name/colors
- Add custom domain (optional, paid)
- Set up GitHub Actions for auto-deployment

---

## 🐛 Quick Troubleshooting

**"Name not available"**
→ Choose a different app name

**"Subscription not found"**
→ Run `az account list` and select: `az account set --subscription "Name"`

**App shows "Application Error"**
→ Check logs: `az webapp log tail --name YOUR-APP --resource-group certproof-rg`

**Can't deploy code**
→ Make sure you're in the project folder and `requirements.txt` exists

---

## 📚 Full Guide

For detailed setup, see [AZURE_SETUP.md](AZURE_SETUP.md)

