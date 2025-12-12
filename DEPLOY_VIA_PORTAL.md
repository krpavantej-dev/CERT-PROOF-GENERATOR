# 🚀 Deploy CertProof via Azure Portal

Your Azure Student subscription has region restrictions. Let's use the Azure Portal instead!

## Step-by-Step Portal Deployment

### Step 1: Create Resource Group
1. Go to https://portal.azure.com
2. Search "Resource groups" → Click "Create"
3. **Resource group**: `certproof-rg`
4. **Region**: Try `Central US` or `West US 2` (these often work for student accounts)
5. Click "Review + create" → "Create"

### Step 2: Create App Service Plan
1. Search "App Service plans" → Click "Create"
2. **Resource Group**: `certproof-rg`
3. **Name**: `certproof-plan`
4. **Operating System**: **Linux**
5. **Region**: Same as resource group (Central US or West US 2)
6. **Pricing tier**: Click "Dev/Test" tab → Select **Free F1**
7. Click "Review + create" → "Create"

### Step 3: Create Web App
1. Search "Web App" → Click "Create"
2. **Resource Group**: `certproof-rg`
3. **Name**: `certproof-YOURNAME-123` (must be globally unique)
4. **Publish**: Code
5. **Runtime stack**: **Python 3.11**
6. **Operating System**: **Linux**
7. **Region**: Same as resource group
8. **App Service Plan**: `certproof-plan`
9. Click "Review + create" → "Create"

### Step 4: Configure App Settings
1. Go to your Web App
2. Settings → **Configuration**
3. **Application settings** → **+ New application setting**
4. Add these settings:
   - `SCM_DO_BUILD_DURING_DEPLOYMENT` = `true`
   - `FLASK_ENV` = `production`
   - `FLASK_DEBUG` = `false`
   - `PORT` = `8000`
   - `SECRET_KEY` = (generate one: run `python -c "import secrets; print(secrets.token_hex(32))"`)
5. Click **Save**

### Step 5: Set Startup Command
1. Settings → **General settings**
2. **Startup Command**: `gunicorn --bind=0.0.0.0:8000 --timeout 600 app:app`
3. Click **Save**

### Step 6: Deploy Code via Local Git
1. Go to **Deployment Center**
2. **Source**: Local Git
3. Click **Save**
4. Copy the **Git clone URL** shown
5. In your terminal:
   ```powershell
   cd C:\Users\krpav\Downloads\devops\cert-proof-generator
   git init
   git add .
   git commit -m "Initial commit"
   git remote add azure <PASTE_GIT_CLONE_URL>
   git push azure main
   ```

### Alternative: Deploy via VS Code
1. Install "Azure App Service" extension in VS Code
2. Right-click your project folder
3. Select "Deploy to Web App"
4. Select your web app
5. Wait for deployment

### Alternative: Deploy via ZIP
1. In your project folder, create a ZIP of all files
2. Go to your Web App → **Deployment Center**
3. **Source**: External Git or Local Git
4. Or use **Advanced Tools (Kudu)**
   - Go to: `https://YOUR-APP-NAME.scm.azurewebsites.net`
   - Click "Debug console" → "CMD"
   - Navigate to `site/wwwroot`
   - Upload your ZIP and extract

## 🎯 Quick Deploy Script (After Portal Setup)

Once you've created the resources in Portal, run this to deploy code:

```powershell
cd C:\Users\krpav\Downloads\devops\cert-proof-generator

# Set your app name
$APP_NAME = "certproof-YOURNAME-123"

# Deploy code
az webapp up --name $APP_NAME --resource-group certproof-rg --runtime "PYTHON:3.11"
```

## ✅ Verify Deployment

Visit: `https://YOUR-APP-NAME.azurewebsites.net`

Test:
- Homepage loads
- Can create a proof
- QR code generates
- Downloads work

## 🆘 If Regions Still Don't Work

**Contact Azure Support:**
1. Go to https://portal.azure.com
2. Search "Help + support"
3. Create a support request
4. Request: "Enable App Service deployment in [region name] for student subscription"
5. Usually resolved within 24 hours

## 💡 Pro Tip

Some student accounts work better with:
- **Central US** (most common)
- **West US 2** 
- **East US** (sometimes restricted)

Try creating resources in Portal with these regions first!


