# 🎯 What You Need to Connect CertProof to Azure

## 📦 Quick Summary

**Total Time**: ~10 minutes  
**Cost**: < $1/month (mostly FREE)  
**Difficulty**: Easy ⭐⭐

---

## ✅ What You Need (Checklist)

### 1. Azure Account (FREE)
- [ ] **Azure Student Account** (Recommended)
  - $100 free credit
  - Sign up: https://azure.microsoft.com/free/students/
  - Need: `.edu` email or student verification
  
  **OR**
  
- [ ] **Azure Free Account**
  - $200 credit for 30 days
  - Sign up: https://azure.microsoft.com/free/
  - Need: Credit card (won't be charged)

### 2. Azure CLI (FREE)
- [ ] Install Azure CLI
  ```powershell
  winget install -e --id Microsoft.AzureCLI
  ```
- [ ] Verify: `az --version`

### 3. Your Project (Already Have ✅)
- [x] Python 3.10+
- [x] CertProof code
- [x] All dependencies in `requirements.txt`

### 4. Two Unique Names
- [ ] **App Name**: `certproof-YOURNAME-2024` (will be `certproof-YOURNAME-2024.azurewebsites.net`)
- [ ] **Storage Name**: `certproofstorage123` (must be globally unique, lowercase)

---

## 🚀 What Happens When You Deploy

### Azure Creates For You:
1. **Resource Group** (`certproof-rg`) - Organizes everything
2. **App Service Plan** (Free F1 tier) - Hosting plan
3. **Web App** - Your Flask application
4. **Storage Account** - For certificate images
5. **Blob Containers** - Organized storage

### You Get:
- ✅ Live website: `https://YOUR-APP-NAME.azurewebsites.net`
- ✅ HTTPS automatically enabled
- ✅ Auto-scaling capability
- ✅ Monitoring and logs
- ✅ 99.95% uptime SLA (on paid tiers)

---

## 💰 Cost Breakdown

| Resource | Tier | Monthly Cost |
|----------|------|--------------|
| App Service | F1 (Free) | **$0.00** |
| Storage Account | LRS (5GB free) | **~$0.02** |
| Data Transfer | First 5GB free | **$0.00** |
| **TOTAL** | | **< $1/month** |

**Note**: Free tier has limits but perfect for learning/showcase!

---

## 📋 Step-by-Step (Super Simple)

### Step 1: Login (30 seconds)
```powershell
az login
```

### Step 2: Edit Script (30 seconds)
Open `scripts/deploy-azure.ps1` and change:
- Line 10: `$APP_NAME = "your-unique-name"`
- Line 12: `$STORAGE_ACCOUNT = "yourstorage123"`

### Step 3: Run Script (5 minutes)
```powershell
.\scripts\deploy-azure.ps1
```

### Step 4: Deploy Code (2 minutes)
```powershell
az webapp up --name your-unique-name --resource-group certproof-rg
```

### Step 5: Set Secret Key (30 seconds)
```powershell
az webapp config appsettings set `
    --name your-unique-name `
    --resource-group certproof-rg `
    --settings SECRET_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

### Step 6: Done! 🎉
Visit: `https://your-unique-name.azurewebsites.net`

---

## 🎓 What This Teaches You (AZ-900)

By deploying this, you'll learn:

✅ **Cloud Concepts**
- PaaS (Platform as a Service)
- Scalability
- High Availability

✅ **Azure Services**
- App Service (web hosting)
- Storage Accounts (file storage)
- Resource Groups (organization)

✅ **DevOps**
- Infrastructure as Code
- CI/CD (with GitHub Actions)
- Monitoring and logging

✅ **Cost Management**
- Free tier optimization
- Resource tagging
- Budget alerts

---

## 📚 Documentation Created For You

I've created these guides:

1. **QUICK_START_AZURE.md** - 5-minute quick start guide
2. **AZURE_SETUP.md** - Complete detailed setup guide
3. **AZURE_CHECKLIST.md** - Step-by-step checklist
4. **WHAT_YOU_NEED.md** - This file (summary)

---

## 🛠️ Files Created For Azure

These files help Azure deploy your app:

- ✅ `startup.sh` - Tells Azure how to run your app
- ✅ `.deployment` - Deployment configuration
- ✅ `.azure/appsettings.json` - App settings template
- ✅ `.github/workflows/deploy-azure.yml` - CI/CD pipeline (optional)

---

## ⚠️ Important Notes

1. **App Name Must Be Unique**
   - No one else can use it globally
   - Try: `certproof-yourname-2024`

2. **Storage Account Name Must Be Unique**
   - Globally unique across all Azure
   - Try: `certproofstorage123` or add numbers

3. **Free Tier Has Limits**
   - App Service F1: 60 min CPU/day, 1GB storage
   - Perfect for learning/showcase
   - Can upgrade later if needed

4. **HTTPS is Automatic**
   - Azure provides SSL certificate
   - Your app is secure by default

---

## 🆘 Common Issues

| Issue | Solution |
|-------|----------|
| "Name not available" | Choose different app name |
| "Not logged in" | Run `az login` |
| "Subscription not found" | Run `az account list` and select one |
| "Deployment failed" | Check logs: `az webapp log tail` |

---

## 🎯 Next Steps After Deployment

1. **Test Everything**
   - Create a proof
   - Download cards
   - Test all features

2. **Share Your App**
   - Post on LinkedIn
   - Share proof links
   - Showcase your AZ-900 skills!

3. **Optional Enhancements**
   - Custom domain
   - GitHub Actions CI/CD
   - Application Insights
   - Custom branding

---

## 📞 Need Help?

1. Check **AZURE_SETUP.md** for detailed guide
2. Check **AZURE_CHECKLIST.md** for step-by-step
3. View logs: `az webapp log tail`
4. Azure Portal: https://portal.azure.com

---

## ✅ Ready to Deploy?

**You have everything you need!**

1. Azure account ✅ (get one if you don't have it)
2. Azure CLI ✅ (install if needed)
3. Project code ✅ (you have this!)
4. Deployment scripts ✅ (already created!)

**Just follow QUICK_START_AZURE.md and you'll be live in 5 minutes! 🚀**

---

**Good luck with your AZ-900 showcase project! 🎓**

